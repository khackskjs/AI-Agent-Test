# Agent 개발 테스트

Agent 개발을 위한 테스트 레포지토리입니다.

## 개발 환경 설정

각 프로젝트의 `.env` 파일에 필요한 환경 변수를 설정합니다.

**Google Agent SDK (`apps/adk/.env`)**

```bash
GOOGLE_API_KEY=your_api_key_here
```

## 프로젝트 구조

```
AI-Agent-Tests/
├── README.md
└── apps/
    └── adk/                    # Google Agent SDK 테스트
        ├── .env                # 환경 변수 설정 파일
        ├── 01_hello_agent/     # 기본 Agent 예제
        └── 02_tools_agent/     # API 연동 Agent 예제
```

### 📁 상세 설명

#### `apps/adk/`

Google Agent Development Kit(ADK)를 활용한 에이전트 개발 예제들이 포함되어 있습니다.

- **01_hello_agent/**: 기본 Agent 구현 테스트
- **02_tools_agent/**: 날씨 API, KBO 정보 API 를 활용한 Agent 예제
