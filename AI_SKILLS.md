# AI 스킬 안내

작성 2026-12-01. 로컬 PC에서 Claude Code·Codex로 이 저장소를 작업할 때 쓸 수 있는 스킬과 도구 개요다.

## 이 저장소에서 먼저 쓸 것

스킬 실험장. 새 스킬은 `skill-creator`로 만들고 여기서 시험한다

## 설치 위치

스킬은 저장소가 아니라 로컬 PC에 사용자 범위로 설치돼 있다. 어느 저장소를 열어도 자동으로 켜진다. 이 파일은 무엇이 있고 언제 쓰는지 알려 주는 안내다.

- Claude Code: `~/.claude/skills/`, 사용자 범위 플러그인, MCP(`~/.claude.json`)
- Codex: `~/.codex/skills/` / 공용 에이전트 폴더: `~/.agents/skills/` (같은 스킬을 복사해 둠)
- 원본 목록과 출처: `fromeasybusiness/00_CONTROL/CLAUDE_SKILLS_INVENTORY.md`
- 새 PC에서는 그 문서의 "다시 설치하는 법"을 따른다.

## 스킬 개요

| 분야 | 스킬 | 언제 쓰나 |
| --- | --- | --- |
| 영상·릴스 | `remotion-*` 14개 (`remotion-best-practices`가 입구) | React 코드로 9:16 릴스·자막·렌더링. 1인 사용자는 Remotion 무료 범위, 라이선스는 `remotion-license`로 확인 |
| 디자인 | `canvas-design`, `theme-factory`, `design-taste-frontend`, `ui-ux-pro-max`, `redesign-existing-projects`, `frontend-design`(플러그인) | 포스터·썸네일·카드 이미지, 페이지 테마, 랜딩 디자인 |
| 마케팅 | `copywriting`, `copy-editing`, `offers`, `cro`, `ab-testing`, `analytics`, `marketing-psychology` | 상세페이지·캡션·오퍼·전환 개선·추적 |
| SEO | `searchfit-seo`(플러그인) | 검색 노출 점검, 콘텐츠 기획, 스키마 |
| Cloudflare | `cloudflare`, `wrangler`, `workers-best-practices`, `workers-development`, `nextjs-on-cloudflare`, `web-perf` | Workers·D1·Pages 이전과 운영, Next.js(vinext), 성능 |
| 개발 습관 | `systematic-debugging`, `test-driven-development`, `verification-before-completion` | 버그 원인 먼저 찾기, 테스트 먼저, "됐다"고 하기 전에 실제로 확인 |
| 테스트 | `webapp-testing` | Playwright로 로컬 웹앱 화면·콘솔 확인 |
| 역분석 | `reverse-engineer-anything` + REA MCP | 배포된 앱·번들 분석 |
| 문서 최신화 | Context7 MCP | 라이브러리 최신 문서 조회 |
| 기본 제공 | `/code-review`, `/simplify`, `/security-review` | 변경 검토·정리·보안 점검 |

## 릴스 로컬 도구

- FFmpeg 9.1(ffmpeg·ffprobe, winget `Gyan.FFmpeg`)
- 한국어 음성: `python -m edge_tts --voice ko-KR-SunHiNeural --text "문장" --write-media out.mp3` (여성 SunHi, 남성 InJoon·Hyunsu). Microsoft 온라인 음성이라 인터넷이 필요하고 대본 문장이 전송된다.
- Windows 기본 음성 Heami는 오프라인이지만 기계음이다.
