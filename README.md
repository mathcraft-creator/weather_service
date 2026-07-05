# Weather Service

Open-Meteo API를 이용해 사용자가 입력한 위치의 오늘 시간별 기온을 조회하고, Matplotlib 그래프를 웹페이지에 표시하는 Flask 앱입니다.

## 로컬 실행

```powershell
uv run --with-requirements requirements.txt python app.py
```

브라우저에서 아래 주소를 엽니다.

```text
http://127.0.0.1:5000
```

## 테스트

```powershell
uv run --with-requirements requirements.txt python -m unittest test_weather_temperature_plot.py test_app.py
```

## 배포

Vercel 배포 설정은 `vercel.json`, `.python-version`, `requirements.txt`에 포함되어 있습니다.
