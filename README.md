# Vibe Design Playbook

AI로 만든 웹·앱 화면을 다듬을 때 쓰는 한국어 프롬프트와 작업 가이드.
Claude Code·Codex에 붙여넣어 쓸 수 있는 **직접 작성한 프롬프트 30개**, 디자인 개선 팁, 검수 체크리스트, 참고 사이트 6곳의 활용법을 모았다.

이 저장소는 MotionSites 등의 유료 프롬프트를 수집한 덤프가 아니다. 공개된 서비스 설명과 출처를 정리하고, 실제 디자인 수정에 사용할 프롬프트를 별도로 작성했다. 공식 서비스와 제휴하지 않는다.

## 바로 시작하기

1. [작업 브리프](prompts/01-project-brief.md)의 입력값을 채운다.
2. [현재 화면 진단](prompts/02-design-audit.md)으로 먼저 고칠 문제를 고른다.
3. [참고 자료 분석](prompts/03-reference-analysis.md) 후 필요한 영역의 프롬프트 하나를 실행한다.
4. 같은 콘텐츠·뷰포트로 [변경 전후 검수](prompts/23-before-after-review.md)를 한다.

기존 화면이 어색하면 글자·간격·정보 위계부터 확인한다. 3D와 애니메이션은 전달할 정보나 상태 변화가 있을 때 추가한다. 이는 이 저장소의 작업 권장 순서이며 모든 제품에 적용되는 실험 결과는 아니다.

## 상황별 바로가기

| 상황 | 먼저 사용할 프롬프트 |
| --- | --- |
| 어디가 문제인지 모르겠다 | [화면 진단](prompts/02-design-audit.md) |
| 레퍼런스를 가져왔는데 적용이 어렵다 | [참고 자료 분석](prompts/03-reference-analysis.md) |
| 글자가 산만하고 여백이 어색하다 | [타이포그래피](prompts/06-typography.md), [여백과 정렬](prompts/07-spacing-layout.md) |
| 가입·구매 버튼이 눈에 안 들어온다 | [CTA](prompts/10-cta.md), [요금제](prompts/11-pricing.md) |
| 모바일에서 깨진다 | [반응형](prompts/15-responsive.md) |
| 동작이 딱딱하거나 과하다 | [작은 모션](prompts/19-micro-interactions.md), [스크롤·3D 판단](prompts/20-cinematic-motion.md) |
| 완성했다고 해도 불안하다 | [검수](prompts/23-before-after-review.md), [체크리스트](guides/checklist.md) |

## 내용

- [프롬프트 30개 전체 목록](prompts/README.md)
- [작업 순서와 도구 사용법](guides/workflow.md)
- [디자인 개선 팁](guides/design-tips.md)
- [완료 체크리스트](guides/checklist.md)
- [참고 사이트 6곳 비교](resources/sites.md)
- [출처·확인 범위·갱신 방법](resources/sources.md)
- [랜딩페이지 적용 예시](examples/landing-page.md)
- [작업 브리프 양식](examples/brief-template.md)

## 확인 범위

서비스 정보 확인일: **2026-12-15**. 공개 페이지의 기능·요금·약관을 확인했다. 유료 계정 내부, 실제 사이트 생성 결과, 사례별 전환 성과를 검증한 자료는 아니다. 요금과 제공 범위는 달라질 수 있다.

프롬프트는 기술 스택을 고정하지 않는다. 화면 확인·브라우저·MCP·영상 분석 기능은 실행하는 AI 환경에 따라 다르다. 도구가 없으면 실제로 확인하지 못한 항목을 미확인으로 남긴다.

## 로컬 문서 검사

Python 3 표준 라이브러리만 사용한다.

```sh
python3 scripts/check_docs.py
```

문서 파일의 상대 링크·앵커, 코드 블록 균형, 프롬프트 목록과 파일의 일치를 확인한다. 외부 링크의 현재 접속 가능 여부나 생성된 UI 품질을 검사하는 명령은 아니다.

## 추가하거나 고칠 때

새 프롬프트는 입력값·실행 범위·완료 기준을 적고 공통 조건을 유지한다. `prompts/catalog.json`과 목록을 함께 갱신한다. 서비스 기능과 요금은 확인 날짜·공식 출처를 적는다. 유료 원문·클립·스크린샷·폰트 파일을 사용 조건 확인 없이 커밋하지 않는다.
