# DeepSeek-R1 Reasoning Agent System

Windows RTX 4080 환경에서 Ollama와 LangGraph를 활용한 자율 추론 에이전트 시스템입니다.

## 🚀 빠른 시작

### 1. 사전 요구사항

- **Ollama** 설치 및 실행 중
- **deepseek-r1:14b** 모델 다운로드 완료
- **Python 3.13+**
- **uv** 패키지 매니저 설치

### 2. 프로젝트 초기화 (이미 완료된 경우 생략)

```powershell
# 프로젝트 초기화
uv init deepseek-agent-system

# 프로젝트 디렉토리로 이동
cd deepseek-agent-system

# 가상환경 생성 및 의존성 설치
uv venv
uv add langgraph langchain-ollama langchain-core pydantic
```

### 3. Ollama 서버 확인

Ollama가 실행 중이고 `deepseek-r1:14b` 모델이 설치되어 있는지 확인:

```powershell
# Ollama 서버 상태 확인
ollama list

# 모델이 없다면 다운로드
ollama pull deepseek-r1:14b
```

### 4. 에이전트 실행

```powershell
# 프로젝트 디렉토리에서 실행
uv run src/main.py
```

또는 가상환경 활성화 후:

```powershell
# 가상환경 활성화 (Windows)
.venv\Scripts\Activate.ps1

# 실행
python src/main.py
```

## 📁 프로젝트 구조

```
deepseek-agent-system/
├── src/
│   └── main.py          # 메인 에이전트 코드
├── pyproject.toml       # 프로젝트 설정 및 의존성
├── README.md            # 이 파일
└── .venv/               # 가상환경 (자동 생성)
```

## 🔧 주요 기능

### 1. LangGraph 기반 에이전트
- **AgentState**: 메시지 히스토리 관리
- **reasoning_node**: DeepSeek-R1의 추론 프로세스 실행
- **Workflow**: 시작 → 추론 → 종료 구조

### 2. DeepSeek-R1 추론 능력 활용
- `<think>` 블록을 통한 단계별 추론 과정 표시
- System Prompt를 통한 추론 프로세스 강제

### 3. 대화형 인터페이스
- 터미널에서 실시간 질문/답변
- 대화 히스토리 유지

## 💻 사용 예시

```
You: 파이썬에서 리스트와 튜플의 차이점은?

Agent: <think>
리스트와 튜플의 차이점을 분석해야 합니다.
1. 리스트는 가변(mutable)이고 튜플은 불변(immutable)입니다.
2. 리스트는 대괄호 [], 튜플은 소괄호 ()를 사용합니다.
3. 성능 측면에서 튜플이 더 빠릅니다.
</think>

리스트와 튜플의 주요 차이점은 다음과 같습니다:
...
```

## 🛠️ 기술 스택

- **LangGraph**: 에이전트 상태 관리 및 워크플로우 제어
- **LangChain Ollama**: Ollama LLM 통합
- **Pydantic**: 데이터 검증
- **uv**: 빠른 Python 패키지 관리

## 📝 주의사항

1. Ollama 서버가 `http://localhost:11434`에서 실행 중이어야 합니다.
2. `deepseek-r1:14b` 모델이 Ollama에 설치되어 있어야 합니다.
3. RTX 4080 환경에서 최적의 성능을 위해 GPU 메모리를 확인하세요.

## 🔍 문제 해결

### Ollama 연결 오류
```powershell
# Ollama 서버 재시작
ollama serve
```

### 모델이 없는 경우
```powershell
# 모델 다운로드
ollama pull deepseek-r1:14b
```

### 가상환경 문제
```powershell
# 가상환경 재생성
uv venv --python 3.13
uv sync
```

## 📄 라이선스

이 프로젝트는 개인 사용 목적으로 제작되었습니다.

