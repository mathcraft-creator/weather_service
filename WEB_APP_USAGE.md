# 날씨 검색 웹페이지 실행 방법

이 프로젝트는 Open-Meteo API와 Matplotlib을 사용해서, 사용자가 입력한 위치의 오늘 시간별 기온 그래프를 웹페이지에 표시합니다.

## 1. 실행 명령

PowerShell에서 프로젝트 폴더로 이동합니다.

```powershell
cd D:\동그라미재단\agent_demo
```

Flask와 Matplotlib을 포함해서 웹 서버를 실행합니다.

```powershell
uv run --with flask --with matplotlib python app.py
```

서버가 실행되면 브라우저에서 아래 주소를 엽니다.

```text
http://127.0.0.1:5000
```

## 2. 사용 방법

1. 입력창에 도시나 지역 이름을 입력합니다.
2. `검색` 버튼을 누릅니다.
3. Open-Meteo에서 위치를 찾고 오늘 1시간 간격 기온 데이터를 불러옵니다.
4. Matplotlib으로 생성한 기온 그래프가 페이지에 표시됩니다.

예시 입력:

```text
Seoul
Busan
Tokyo
New York
Berlin
```

## 3. 서버 종료

PowerShell에서 실행 중인 서버를 종료하려면 `Ctrl + C`를 누릅니다.

## 4. 테스트 실행

웹 API와 그래프 helper 테스트를 함께 실행하려면 아래 명령을 사용합니다.

```powershell
uv run --with flask --with matplotlib python -m unittest test_weather_temperature_plot.py test_app.py
```

정상이라면 마지막에 아래처럼 표시됩니다.

```text
OK
```

## 5. 참고

이 PC에서는 `python` 명령이 직접 설치되어 있지 않거나 PATH에 등록되어 있지 않을 수 있습니다. 그래서 이 문서는 `uv run ... python ...` 방식으로 실행합니다.

## 6. Vercel 배포 준비 파일

Vercel 배포를 위해 아래 파일을 사용합니다.

```text
app.py
requirements.txt
.python-version
vercel.json
templates/index.html
static/styles.css
weather_temperature_plot.py
```

Vercel의 Python Runtime은 루트의 `app.py`에서 top-level `app` 변수를 Flask 앱으로 로드합니다. `requirements.txt`는 Flask와 Matplotlib 의존성을 설치하고, `.python-version`은 Python 3.12 런타임을 지정합니다.

## 7. Vercel CLI로 배포

Vercel CLI가 없다면 설치합니다.

```powershell
npm install -g vercel
```

프로젝트 폴더에서 로그인합니다.

```powershell
vercel login
```

프리뷰 배포를 실행합니다.

```powershell
vercel
```

운영 배포를 실행합니다.

```powershell
vercel --prod
```

## 8. GitHub 연동으로 배포

1. 이 프로젝트를 GitHub 저장소에 push합니다.
2. Vercel 대시보드에서 `Add New Project`를 선택합니다.
3. GitHub 저장소를 import합니다.
4. Framework Preset은 자동 감지를 사용합니다.
5. Build Command와 Output Directory는 비워둡니다.
6. Deploy를 누릅니다.

## 9. Vercel 배포 후 확인

배포 URL에서 웹페이지가 열리는지 확인합니다.

```text
https://your-project.vercel.app
```

API도 직접 확인할 수 있습니다.

```text
https://your-project.vercel.app/api/weather?location=Seoul
```
