# 🚀 설치 및 실행 가이드

## Windows RTX 4080 환경 설정

### 1단계: Ollama 확인

```powershell
# Ollama가 설치되어 있는지 확인
ollama --version

# Ollama 서버 실행 (별도 터미널)
ollama serve

# deepseek-r1:14b 모델 다운로드 (아직 없다면)
ollama pull deepseek-r1:14b

# 모델 목록 확인
ollama list
```

### 2단계: uv 설치 (아직 없다면)

```powershell
# uv 설치 (PowerShell)
irm https://astral.sh/uv/install.ps1 | iex

# 또는 pip를 통해
pip install uv
```

### 3단계: 프로젝트 설정

현재 프로젝트는 이미 초기화되어 있습니다. 새로 시작하려면:

```powershell
# 프로젝트 디렉토리로 이동
cd deepseek-agent-system

# 가상환경 생성 (이미 생성되어 있음)
uv venv

# 의존성 설치 (이미 설치되어 있음)
uv sync
```

### 4단계: 에이전트 실행

```powershell
# 방법 1: uv run 사용 (권장)
uv run src/main.py

# 방법 2: 가상환경 활성화 후 실행
.venv\Scripts\Activate.ps1
python src/main.py

# 방법 3: 스크립트로 실행 (pyproject.toml에 설정됨)
uv run deepseek-agent
```

## 📋 전체 명령어 순서 (처음부터)

```powershell
# 1. 프로젝트 디렉토리로 이동
cd deepseek-agent-system

# 2. Ollama 서버 실행 확인 (별도 터미널에서)
# ollama serve

# 3. 모델 확인
ollama list

# 4. 에이전트 실행
uv run src/main.py
```

## ✅ 실행 확인 체크리스트

- [ ] Ollama 서버가 `http://localhost:11434`에서 실행 중
- [ ] `deepseek-r1:14b` 모델이 설치되어 있음
- [ ] Python 3.13+ 설치됨
- [ ] uv 패키지 매니저 설치됨
- [ ] 프로젝트 의존성이 설치됨 (`uv sync` 완료)

## 🐛 문제 해결

### 문제: "Connection refused" 오류
**해결**: Ollama 서버가 실행 중인지 확인
```powershell
ollama serve
```

### 문제: "Model not found" 오류
**해결**: 모델 다운로드
```powershell
ollama pull deepseek-r1:14b
```

### 문제: "uv: command not found"
**해결**: uv 설치
```powershell
irm https://astral.sh/uv/install.ps1 | iex
```

### 문제: 가상환경 오류
**해결**: 가상환경 재생성
```powershell
Remove-Item -Recurse -Force .venv
uv venv
uv sync
```

## 💡 팁

1. **별도 터미널에서 Ollama 실행**: Ollama 서버는 백그라운드에서 계속 실행되어야 합니다.
2. **GPU 메모리 확인**: RTX 4080에서 14B 모델은 약 8-10GB VRAM을 사용합니다.
3. **첫 실행 시 느림**: 모델이 처음 로드될 때는 시간이 걸릴 수 있습니다.

