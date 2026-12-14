# Light container for the Hugging Face Space: Streamlit UI only.
FROM python:3.11-slim
RUN useradd -m -u 1000 user
WORKDIR /home/user/app
COPY --chown=user requirements-demo.txt .
RUN pip install --no-cache-dir -r requirements-demo.txt
COPY --chown=user app.py ./
COPY --chown=user src ./src
COPY --chown=user .streamlit ./.streamlit
USER user
EXPOSE 7860
CMD ["streamlit", "run", "app.py", "--server.port=7860", "--server.address=0.0.0.0", "--server.headless=true"]
