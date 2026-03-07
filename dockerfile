FROM apache/spark:4.1.0

# Install pytest to tmp to avoid having to use the root user
RUN pip install --no-cache-dir --target ./tmp pytest-spark
ENV PYTHONPATH=./tmp
# TODO: investigate delta-spark for delta-table compatability?

# copy code and tests
COPY ./src src
COPY ./tests src

# cmd pytest for convenience
CMD ["python3", "-m", "pytest", "-v"]
