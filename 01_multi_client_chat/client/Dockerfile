#Python 베이스 이미지
FROM python:3.11-slim

#작업 디렉토리 생성
WORKDIR /app

#코드 복사
COPY client.py .

#컨테이너 시작 시 클라이언트 실행
CMD ["python", "client.py"]
