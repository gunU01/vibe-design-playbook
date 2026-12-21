import AppKit
import WebKit

// Exercise only the offline demo. No external services or real publish action.
@main final class ApprovalFixtureCheck: NSObject, WKNavigationDelegate {
    private var web: WKWebView!
    private var fixture: URL!
    private var step = 0
    private let cases: [(String, CGFloat)] = [("before",390),("after",390),("after",1100)]

    static func main() {
        let app = NSApplication.shared
        app.setActivationPolicy(.prohibited)
        let check = ApprovalFixtureCheck()
        guard CommandLine.arguments.count == 2 else { check.fail("expected the fixture HTML path") }
        check.fixture = URL(fileURLWithPath: CommandLine.arguments[1]).standardizedFileURL
        check.load()
        DispatchQueue.main.asyncAfter(deadline: .now() + 25) { check.fail("timed out") }
        app.run()
    }

    private func load() {
        let (variant,width)=cases[step]
        let config=WKWebViewConfiguration()
        config.websiteDataStore = .nonPersistent()
        web=WKWebView(frame: NSRect(x:0,y:0,width:width,height:760),configuration:config)
        web.navigationDelegate=self
        var url=URLComponents(url:fixture,resolvingAgainstBaseURL:false)!
        url.queryItems=[URLQueryItem(name:"variant",value:variant)]
        web.loadFileURL(url.url!,allowingReadAccessTo:fixture.deletingLastPathComponent())
    }

    func webView(_ current: WKWebView, didFinish navigation: WKNavigation!) {
        current.callAsyncJavaScript("""
        const $ = id => document.getElementById(id);
        const must = (ok, reason) => { if (!ok) throw Error(reason); };
        const click = id => $(id).click();
        const wait = ms => new Promise(resolve => setTimeout(resolve,ms));
        const waitFor = async (predicate,reason) => {
          for(let i=0;i<30;i++){ if(predicate())return; await wait(60); }
          throw Error(reason);
        };
        must(document.documentElement.dataset.variant===variant,"variant did not load");
        must(document.querySelector("h2").textContent==="Calendar improvements","fixture content differs");
        must(innerWidth===width && document.documentElement.scrollWidth<=width+1,"viewport overflow");
        const primary=$("primary"), panel=$("approval"), status=$("state"), badge=$("badge");
        const attempts=()=>Number($("app").dataset.attempts);
        if (variant==="before") {
          click("primary"); click("primary");
          must(attempts()===2 && !panel.open,"baseline no longer exposes the duplicate-action difference");
          must(!status.hasAttribute("role"),"baseline unexpectedly announces status");
          return true;
        }
        must(status.getAttribute("role")==="status","missing live status");
        click("primary");
        must(panel.open && document.activeElement===$("dismiss") && attempts()===0,"review must precede publish, focus cancel");
        click("dismiss");
        await waitFor(()=>!panel.open&&document.activeElement===primary,"cancel should restore focus");
        must(attempts()===0,"closing the dialog started a publish");
        click("primary"); click("confirm"); click("confirm");
        must(attempts()===1 && primary.disabled,"duplicate confirmation started another publish");
        click("stop");
        await wait(510);
        must(badge.textContent==="Draft" && status.textContent.includes("cancelled"),"cancelled action still published");
        $("fail-next").checked=true;
        click("primary"); click("confirm");
        await waitFor(()=>status.textContent.includes("failed"),"failed publish didn't offer recovery");
        must(attempts()===2 && badge.textContent==="Draft" && primary.textContent.includes("retry"),"retry path lost the draft");
        click("primary"); click("confirm"); click("confirm");
        await waitFor(()=>badge.textContent==="Published","retry did not finish");
        click("primary");
        must(attempts()===3 && !panel.open && primary.getAttribute("aria-disabled")==="true","published item can be triggered again");
        return true;
        """,arguments:["variant":cases[step].0,"width":Int(cases[step].1)],in:nil,in:.page) { result in
            guard (try? result.get()) as? Bool == true else { self.fail(String(describing:result)) }
            print("PASS: \(self.cases[self.step].0) at \(Int(self.cases[self.step].1))px")
            self.step += 1
            if self.step==self.cases.count { exit(0) }
            self.load()
        }
    }

    private func fail(_ reason: String) -> Never {
        fputs("Approval fixture: \(reason)\n",stderr)
        exit(1)
    }
}
