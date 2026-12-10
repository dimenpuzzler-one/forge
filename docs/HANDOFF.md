# Handoff

## 세션 마감 · 2026-12-10 — skills.sh 재동기화, cp949 수정, oracross SEO 실사용

새 세션은 `AGENTS.md` 규칙대로 `MAIL_TO_LLM.md`, `AI_COLLABORATION_HISTORY.md`를 먼저 한 번 읽습니다.

### 바뀐 것

| 항목 | 상태 |
|---|---|
| `85fc84f` fix(cli): cp949 같은 옛 콘솔 코드 페이지에서 `forge inspect`가 em dash·이모지로 멈추던 문제 | 커밋됨, **origin에 아직 안 올림**(main이 origin보다 1개 앞섬). 회귀 테스트 `tests/integration/test_cli_console_encoding.py`, 전체 133 통과·1 건너뜀 |
| skills.sh 인증 | 12-02에 Forge Vercel 프로젝트를 지우면서 토큰 출처가 사라졌음. 토큰 발급 전용 빈 Vercel 프로젝트 `forge-skills-auth`(팀 `withclaudefirst`, 배포 없음)를 만들고, 레포 밖 `~/.forge/vercel-auth`를 거기에 연결함 |
| 레지스트리 | 12-09 skills.sh 전체 동기화: 92,642개(8월 9,610개). 약 40분, 186페이지 |
| 로컬 import | `~/.claude/plugins/.../searchfit-seo/1.0.0/skills` → `local/searchfit-seo/*` 11개 |
| 상세 캐시 | SEO 스킬 12개 상세·감사 저장(`agricidaniel/claude-seo/*`, `iannuttall/seo/seo`, `coreyhaines31/marketingskills/seo-audit`, `agricidaniel/claude-blog/blog-cannibalization`, `addyosmani/web-quality-skills/core-web-vitals` 등) |

### 토큰 갱신 (약 12시간마다 만료)

skills.sh가 받는 인증은 Vercel 프로젝트 OIDC 토큰 하나뿐입니다(skills.sh/docs/api 확인). 지금 토큰은 2026-12-10 13:22 UTC에 만료됩니다. 401이 나면:

```powershell
cd $HOME\.forge\vercel-auth; vercel env pull .env.local --yes
```

그다음 `.env.local`의 `VERCEL_OIDC_TOKEN` 한 줄만 `~/.forge/credentials.env`로 옮기고 `.env.local`은 지웁니다. 값은 출력하지 않습니다. 이 수작업을 없애는 자동 갱신은 별도 작업 카드로 제안해 두었고 아직 시작 전입니다.

### oracross에 써 본 결과 (Forge 실사용 근거)

Forge `plan`이 승인한 스킬의 점검표로 oracross.com을 점검했고, 결과는 oracross main에 배포됐습니다(`7404dd3`~`e81841c`). 상세 기록과 스킬 평가는 oracross 레포 `docs/operations/seo-snapshots/README.md`에 있습니다.

- 쓸모 있었던 것: `blog-cannibalization`(점성술 문서 두 편의 같은 검색어 경쟁), `seo-technical`(보안 헤더 4개 없음), `seo-content`·`seo-geo`(외부 출처 인용 0개, 자미두수 허브 본문 부족)
- 새로 나온 것 없음: `seo-schema`, `core-web-vitals`(LCP 0.4~1.05초, CLS 0)
- 실행 안 함: `iannuttall/seo/seo`(외부 CLI `npx -y seo`와 구글 로그인 필요)
- 공통 한계: claude-seo 스킬은 자기 보조 스크립트와 유료 API(DataForSEO)를 전제로 쓰여 있어 점검표 부분만 쓸 수 있었습니다.

### 발견했지만 손대지 않은 Forge 문제

1. **감사 판정 불일치**: 같은 스킬이 `inspect`와 `plan`에서 다르게 나옵니다. 예: `seo-skills/seo-audit-skill/seo-audit`는 `inspect`에서 warn/medium, `plan`에서는 fail/high. `agricidaniel/claude-seo/seo-audit`는 `inspect` pass/low, `plan` warn/medium. `plan`이 upstream 감사까지 합치는 것으로 보이지만 확인하지 않았습니다.
2. **오프라인 stub 선택 품질**: 의미 판단이 아니라 단어 겹침이라, SEO 목표에 `vercel/next.js/docs-diagrams` 같은 후보가 올라옵니다. 실제 선택은 사람이 스킬을 읽고 했습니다.
3. **동기화 시간**: 카탈로그가 10배 커져 전체 동기화가 40분 걸립니다. `--if-stale`은 있지만 변경분만 받는 방식은 없습니다.

### 다음 할 일

1. `85fc84f` 푸시 여부 결정
2. 토큰 자동 갱신 작업 시작 여부 결정(제안 카드)
3. 위 Forge 문제 1번 조사(감사 판정 일관성)
4. 2주 뒤(12-23) oracross `pnpm seo:pulse` 결과로 이번 스킬 기반 변경의 효과를 Forge `learn`에 기록: `forge learn latest <skill-id> --contribution ...`

## 인프라 방향 갱신 · 2026-12-02

포트폴리오는 Vercel을 유지하며 Forge는 기존 로컬 CLI로 유지한다.

## 세션 마감 · 2026-12-02

이전 점검에서 기존 Vercel 별칭과 API는 404를 반환했습니다. 로컬 CLI를 유지하는 판정으로 호스팅 정리를 마쳤습니다.
