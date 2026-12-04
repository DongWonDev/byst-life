# byst.life

BYST 사주코드의 공개 정책 페이지(https://byst.life)입니다.

| 주소 | 원본 |
| --- | --- |
| `/` | `content/index.md` |
| `/privacy/` | `content/privacy.md` (앱 저장소 `legal/privacy/privacy-policy.ko.md` 사본) |
| `/terms/` | `content/terms.md` (앱 저장소 `legal/terms/terms-of-service.ko.md` 사본) |
| `/account-deletion/` | `content/account-deletion.md` |

## 수정 방법

1. `content/`의 Markdown을 고친다. 개인정보 처리방침·이용약관은 앱 저장소의
   `legal/` 원문을 먼저 고친 뒤 이 저장소로 복사한다.
2. `pip install markdown` 후 `python3 tools/build.py`로 HTML을 다시 만든다.
3. 생성된 HTML까지 함께 커밋한다. GitHub Pages가 저장소 루트를 그대로 게시한다.

비밀정보(키, 토큰, 내부 메모)는 이 저장소에 넣지 않는다.
