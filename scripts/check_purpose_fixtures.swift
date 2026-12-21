import AppKit
import WebKit

@main final class FixtureCheck: NSObject, WKNavigationDelegate {
  let cases = ["chat", "calendar", "booking"].flatMap { kind in
    ["before", "after"].flatMap { view in [390, 1100].map { (kind, view, $0) } }
  }
  var i = 0
  var web: WKWebView!
  var page: URL!
  var output: URL?

  static func main() {
    NSApplication.shared.setActivationPolicy(.prohibited)
    let tester = FixtureCheck()
    tester.page = URL(fileURLWithPath: CommandLine.arguments[1])
    if CommandLine.arguments.count == 3 {
      tester.output = URL(fileURLWithPath: CommandLine.arguments[2], isDirectory: true)
    }
    tester.load()
    DispatchQueue.main.asyncAfter(deadline: .now() + 35) { tester.fail("timeout") }
    NSApplication.shared.run()
  }
  func fail(_ message: String) -> Never {
    fputs("FAIL \(cases[i]): \(message)\n", stderr)
    exit(1)
  }
  func load() {
    let (kind, view, width) = cases[i]
    let config = WKWebViewConfiguration()
    config.websiteDataStore = .nonPersistent()
    web = WKWebView(frame: NSRect(x: 0, y: 0, width: width, height: 670), configuration: config)
    web.navigationDelegate = self
    var url = URLComponents(url: page, resolvingAgainstBaseURL: false)!
    url.queryItems = [URLQueryItem(name: "case", value: kind), URLQueryItem(name: "view", value: view)]
    web.loadFileURL(url.url!, allowingReadAccessTo: page.deletingLastPathComponent())
  }
  func webView(_ webView: WKWebView, didFinish navigation: WKNavigation!) {
    let (kind, view, width) = cases[i]
    guard let output else { exercise(webView); return }
    let snapshot = WKSnapshotConfiguration()
    snapshot.rect = webView.bounds
    snapshot.snapshotWidth = NSNumber(value: width)
    webView.takeSnapshot(with: snapshot) { image, error in
      guard let data = image?.tiffRepresentation,
            let bitmap = NSBitmapImageRep(data: data),
            let png = bitmap.representation(using: .png, properties: [:]) else {
        self.fail("snapshot: \(String(describing: error))")
      }
      do { try png.write(to: output.appendingPathComponent("\(kind)-\(view)-\(width).png")) }
      catch { self.fail(String(describing: error)) }
      self.exercise(webView)
    }
  }
  func exercise(_ webView: WKWebView) {
    let (kind, view, width) = cases[i]
    webView.callAsyncJavaScript("""
      const $ = id => document.getElementById(id);
      const must = (pass, label) => { if (!pass) throw Error(label); };
      const click = id => $(id).click();
      const focus = id => document.activeElement === $(id);
      const fits = () => innerWidth === width && document.documentElement.scrollWidth <= width + 1;
      const shown = el => el.getBoundingClientRect().bottom < innerHeight && el.getBoundingClientRect().height > 0;
      must(document.documentElement.dataset.view === view && $('app').dataset.case === kind, "wrong rendering");
      must((document.querySelector('.promo') !== null) === (view === 'before'), "comparison is missing");
      must(document.querySelectorAll('h1').length === 1 && fits(), "heading or viewport overflow");
      if (kind === 'chat') {
        must(shown($('start')), "start out of view");
        click('start');
        must(focus('end') && $('status').textContent.includes('Looking'), "search feedback or focus");
        click('end');
        must(focus('start') && $('chat').hidden, "cancel must restore start");
        click('start');
        for (let i=0; i<30 && $('chat').hidden; i++) await new Promise(r=>setTimeout(r,65));
        must(focus('message') && !$('chat').hidden && fits(), "match flow, focus, or overflow");
        $('message').value = 'A test message';
        $('chat-form').requestSubmit();
        must($('messages').textContent === 'A test message', "message missing");
        click('end');
        must(focus('start') && $('chat').hidden && $('status').textContent === 'Chat ended.', "leave flow");
      } else if (kind === 'calendar') {
        must(shown($('event-form').querySelector('button')), "add out of view");
        must($('events').children.length===2, "original events lost");
        click('next');
        must(!$('empty').hidden && focus('prev'), "empty date or keyboard focus");
        $('event-name').value = 'New event';
        $('event-form').requestSubmit();
        must($('empty').hidden && $('events').textContent==='New event' && focus('event-name'), "event not added");
        click('prev');
        must($('events').children.length===2 && focus('next') && fits(), "previous day changed");
      } else {
        const button=$('booking-form').querySelector('button');
        must(shown(button), "confirmation out of view");
        button.click();
        const choices=[...$('booking-form').querySelectorAll('input')];
        must(document.activeElement===choices[0] && $('status').textContent.includes('Choose'), "validation missing");
        choices[1].click(); button.click();
        must(focus('edit') && $('booking-form').hidden && $('status').textContent.includes('14:30'), "confirmation missing");
        click('edit');
        must(document.activeElement===choices[1] && choices[1].checked && fits(), "time edit did not restore selection");
      }
      return true;
      """, arguments: ["kind": kind, "view": view, "width": width], in: nil, in: .page) { result in
      guard (try? result.get()) as? Bool == true else { self.fail(String(describing: result)) }
      print("PASS: \(kind) \(view) \(width)px")
      self.i += 1
      if self.i == self.cases.count { exit(0) }
      self.load()
    }
  }
}
