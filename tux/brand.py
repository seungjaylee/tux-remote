#!/usr/bin/env python3
"""TUX 원격지원 브랜딩 적용 스크립트.

빌드 전에 실행하면 hbb_common 의 기본 서버 주소·공개키·앱 이름을 TUX 값으로 바꾼다.
기본값은 아래 DEFAULT_* 이고, 환경변수로 덮어쓸 수 있다:
  TUX_SERVER   예: rd.tux.co.kr
  TUX_PUB_KEY  중계 서버의 id_ed25519.pub 내용
  TUX_APP_NAME 기본값 TUXRemote (설정 폴더·서비스 이름에 쓰이므로 영문/공백 없음 권장)
"""
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# TUX 중계 서버 (AWS Lightsail, 43.203.91.116). 공개키라서 저장소에 넣어도 됨.
DEFAULT_SERVER = "rd.tux.co.kr"
DEFAULT_PUB_KEY = "uxRQsI0PfgVhr8FTUygt46BcLPPYWfSmDBOQaGkSjiI="

CONFIG = ROOT / "libs" / "hbb_common" / "src" / "config.rs"


def sub_once(text: str, pattern: str, repl: str, label: str) -> str:
    new, n = re.subn(pattern, repl, text, count=1)
    if n != 1:
        sys.exit(f"[brand] '{label}' 위치를 찾지 못함: {pattern}")
    return new


def main() -> None:
    # Windows 빌드 서버 콘솔에서 한글 출력 오류 방지
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    server = os.environ.get("TUX_SERVER", DEFAULT_SERVER).strip()
    key = os.environ.get("TUX_PUB_KEY", DEFAULT_PUB_KEY).strip()
    app = os.environ.get("TUX_APP_NAME", "TUXRemote").strip()
    if not server or not key:
        sys.exit("[brand] TUX_SERVER 와 TUX_PUB_KEY 가 필요함")

    text = CONFIG.read_text(encoding="utf-8")
    text = sub_once(text, r'RwLock::new\("RustDesk"\.to_owned\(\)\)',
                    f'RwLock::new("{app}".to_owned())', "APP_NAME")
    text = sub_once(text, r'pub const RENDEZVOUS_SERVERS: &\[&str\] = &\[[^\]]*\];',
                    f'pub const RENDEZVOUS_SERVERS: &[&str] = &["{server}"];', "RENDEZVOUS_SERVERS")
    text = sub_once(text, r'pub const RS_PUB_KEY: &str = "[^"]*";',
                    f'pub const RS_PUB_KEY: &str = "{key}";', "RS_PUB_KEY")
    CONFIG.write_text(text, encoding="utf-8")
    print(f"[brand] 적용 완료: app={app}, server={server}")


if __name__ == "__main__":
    main()
