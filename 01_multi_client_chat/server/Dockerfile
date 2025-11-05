#Python 베이스 이미지
FROM python:3.11-slim

#작업 디렉토리 생성
WORKDIR /app

#코드 복사
COPY server.py .

#포트 노출
EXPOSE 5000

#컨테이너 시작 시 서버 실행
CMD ["python", "server.py"]