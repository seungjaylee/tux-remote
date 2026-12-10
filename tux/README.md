# TUX 원격지원

RustDesk(AGPL-3.0) 를 바탕으로 만든 턱스 고객 원격지원 프로그램입니다.
원본: https://github.com/rustdesk/rustdesk — 이 저장소의 모든 변경은 AGPL-3.0 에 따라 공개됩니다.

## 바꾼 것
- `tux/brand.py`: 빌드 전에 앱 이름(TUXRemote), 중계 서버(rd.tux.co.kr), 서버 공개키를 넣음
- `.github/workflows/flutter-build.yml`: `windows-only` 옵션, 턱스 설정 단계 추가
- `.github/workflows/tux-build.yml`: Windows 빌드 실행용 (Actions 탭에서 수동 실행)

## 중계 서버
- 위치: tux.co.kr 서버 `/opt/rustdesk-server` (docker compose, hbbs + hbbr)
- 포트: TCP 21115-21117, UDP 21116
