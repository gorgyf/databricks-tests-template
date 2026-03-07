# Template to run databricks tests for pyspark and pytest

The dockerfile isn't required for the CI/CD. The pipeline requires only the official apache/spark image. This setup is intended for situations where building your own image for your CI/CD pipeline is not possible or inconvienent.

Hower dockerfile, for local tests the dockerfile is quite handy.

```
docker build -t databrickstests .
docker run databrickstests
```
