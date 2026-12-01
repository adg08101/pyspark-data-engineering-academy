# PySpark Data Engineering Academy

> A hands-on learning environment for building reliable, scalable data pipelines with Python, Apache Spark and modern data engineering practices.

![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![PySpark](https://img.shields.io/badge/PySpark-4.0.3-E25A1C?logo=apachespark&logoColor=white)
![Java](https://img.shields.io/badge/Java-17-ED8B00)
![Status](https://img.shields.io/badge/Status-In%20Development-blue)

## Overview

PySpark Data Engineering Academy is a practical, portfolio-oriented project designed to develop data engineering skills through progressive lessons, exercises, automated tests and end-to-end data pipelines.

The academy bridges SQL development, Python programming, distributed data processing and production-oriented engineering practices. Its goal is to go beyond isolated examples by building reusable, testable and maintainable data solutions.

## Learning objectives

- Understand Apache Spark architecture, lazy evaluation, partitions and distributed execution.
- Process structured and semi-structured data using PySpark DataFrames and Spark SQL.
- Design ETL and ELT pipelines with reusable ingestion and transformation components.
- Implement data quality checks, schema validation and automated testing.
- Organize datasets using Bronze, Silver and Gold layers.
- Optimize pipelines through execution-plan analysis, partitioning and join strategies.
- Explore orchestration, CI/CD and cloud data engineering integrations.

## Technology stack

| Technology | Purpose |
|---|---|
| Python 3.11 | Application and pipeline development |
| Apache Spark / PySpark 4.0.3 | Distributed data processing |
| OpenJDK 17 | Spark JVM runtime |
| Spark SQL | SQL-based transformations and analytics |
| Pandas / PyArrow | Local analysis and columnar data interoperability |
| Parquet | Columnar data storage |
| Pytest | Automated tests and data validation |
| Jupyter | Interactive learning and experimentation |
| Ruff | Python linting and formatting |
| Git / GitHub | Version control and planned CI/CD |
| VS Code | Local development environment |

The initial target is local execution on Windows. Cloud integrations, orchestration and additional storage technologies are learning roadmap items rather than required runtime dependencies.

## Repository structure

The following is the intended repository layout; directories and modules are introduced as the academy evolves.

```text
pyspark-data-engineering-academy/
├── .github/workflows/       # CI/CD workflows
├── config/                  # Pipeline and Spark configuration
├── src/
│   ├── ingestion/           # Data extraction and ingestion
│   ├── transformations/     # Reusable data transformations
│   ├── pipelines/           # End-to-end workflows
│   ├── data_quality/        # Data validation rules
│   └── utils/               # Shared utilities and Spark session factory
├── lessons/                 # Progressive learning modules
├── notebooks/               # Interactive examples
├── exercises/               # Hands-on challenges
├── solutions/               # Reference implementations
├── data/
│   ├── raw/                 # Original source datasets
│   ├── samples/             # Small reproducible datasets
│   ├── bronze/              # Ingested data
│   ├── silver/              # Cleaned and standardized data
│   └── gold/                # Business-ready datasets
├── tests/                   # Unit, integration and data quality tests
├── projects/                # End-to-end portfolio projects
├── docs/                    # Technical documentation
├── scripts/                 # Development and operational scripts
├── sql/                     # SQL exercises and queries
├── infrastructure/          # Future deployment configurations
├── verify_environment.py    # Local Spark environment verification
├── requirements.txt         # Python dependencies
├── .gitignore
└── README.md
```

## Getting started

### 1. Prerequisites

Install Python 3.11, Java 17 (JDK), Git and optionally VS Code. Ensure Python and Java are available on your `PATH`, and configure `JAVA_HOME` to point to the installed JDK if necessary.

```powershell
python --version
java -version
git --version
```

### 2. Set up the local environment

Clone or download this repository using its GitHub Code menu, then open a PowerShell terminal inside the repository root.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If the dependency manifest has not yet been created, initialize it with:

```powershell
python -m pip install pyspark==4.0.3 pandas pyarrow pytest jupyter ruff
python -m pip freeze > requirements.txt
```

### 3. Verify the Spark environment

```powershell
python .\verify_environment.py
```

A successful verification should initialize a Spark session using `local[*]`, display the Python and Spark versions, execute a DataFrame operation and finish without an exception.

### 4. Run your first Spark example

Create a file named `hello_spark.py` in the repository root:

```python
from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = (
    SparkSession.builder
    .appName("DataEngineeringAcademy")
    .master("local[*]")
    .getOrCreate()
)

try:
    df = spark.range(1, 6).withColumn("square", F.col("id") ** 2)
    df.show()
finally:
    spark.stop()
```

```powershell
python .\hello_spark.py
```

## Data architecture

```mermaid
flowchart LR
    A[Source data] --> B[Ingestion]
    B --> C[Bronze: raw data]
    C --> D[Cleaning and validation]
    D --> E[Silver: standardized data]
    E --> F[Business transformations]
    F --> G[Gold: analytics-ready data]
    G --> H[Analytics and BI]
    Q[Data quality and automated tests] -.-> C
    Q -.-> E
    Q -.-> G
```

This layered architecture separates ingestion, standardization and business logic, supporting reproducibility, traceability and maintainability. The layers can initially use local Parquet files; transactional lakehouse technologies may be explored later.

## Learning roadmap

| Module | Focus | Practical outcome |
|---|---|---|
| 01 | Environment and Spark fundamentals | Configure Spark and execute a first job |
| 02 | DataFrames and schemas | Read, inspect and manipulate structured data |
| 03 | Spark SQL | Query datasets using SQL and temporary views |
| 04 | Transformations and aggregations | Build reusable business transformations |
| 05 | Joins and window functions | Combine datasets and calculate analytical metrics |
| 06 | File formats and storage | Work with CSV, JSON and Parquet |
| 07 | ETL and ELT | Build reusable batch-processing pipelines |
| 08 | Data quality and testing | Validate schemas, completeness and business rules |
| 09 | Performance optimization | Analyze execution plans, shuffles and partitions |
| 10 | Medallion architecture | Build Bronze, Silver and Gold pipelines |
| 11 | CI/CD and orchestration | Automate validation and pipeline execution |
| 12 | Cloud data engineering | Explore GCP, BigQuery and managed Spark platforms |
| 13 | Structured Streaming | Explore incremental and streaming processing |
| 14 | Capstone project | Deliver a documented end-to-end data solution |

The roadmap is planned curriculum, not a claim that every module is already implemented.

## Engineering standards

- Keep transformations modular and independently testable.
- Use explicit schemas where appropriate and document assumptions.
- Separate configuration from business logic.
- Reuse a centralized SparkSession factory as the project grows.
- Favor built-in Spark functions over Python UDFs when practical.
- Avoid collecting large distributed datasets into driver memory.
- Design repeatable pipelines and validate data at each layer.
- Keep credentials, virtual environments, logs and generated datasets out of version control.

## Testing and code quality

Once test modules and source code are available, run the following from the repository root:

```powershell
python -m pytest tests/ -v
python -m ruff check .
python -m ruff format --check .
```

Testing will cover transformation logic, schemas, null handling, duplicate detection, business rules and end-to-end pipeline behavior. Tests should use small deterministic datasets.

## Planned portfolio projects

| Project | Skills demonstrated |
|---|---|
| Retail sales analytics | Joins, aggregations, dimensional modeling and business KPIs |
| Customer data integration | Schema validation, deduplication and data cleansing |
| Medallion data pipeline | Layered storage, ETL, data quality and reproducibility |
| Cloud analytics pipeline | Cloud storage, BigQuery integration and analytical workloads |
| Streaming event processing | Structured Streaming, event-time processing and checkpoints |

## Windows troubleshooting

Spark may emit warnings about missing `winutils.exe`, unset `HADOOP_HOME` or unavailable native Hadoop libraries. These warnings alone do not establish that Spark has failed; check whether the verification script actually completes.

If a Python worker fails to connect back to Spark, check that the active virtual environment is being used. Before creating a Spark session, try setting the worker and driver Python executables explicitly in PowerShell:

```powershell
$env:PYSPARK_PYTHON = (Get-Command python).Source
$env:PYSPARK_DRIVER_PYTHON = $env:PYSPARK_PYTHON
python .\verify_environment.py
```

If the problem persists, inspect the full exception, local firewall rules and loopback connectivity. Do not treat a successful Spark session initialization alone as proof that Python worker execution works.

## Official learning resources

- [Apache Spark documentation](https://spark.apache.org/docs/4.0.3/)
- [PySpark documentation](https://spark.apache.org/docs/4.0.3/api/python/)
- [Python documentation](https://docs.python.org/3.11/)
- [Apache Parquet](https://parquet.apache.org/)
- [Pytest documentation](https://docs.pytest.org/)
- [Google BigQuery documentation](https://cloud.google.com/bigquery/docs)

## Project status

**In active development.** The academy starts with local environment setup and evolves incrementally toward reusable pipelines, automated quality checks and real-world data engineering projects.

## Contributing

Suggestions, bug reports, learning resources and improvements are welcome. Use GitHub issues to propose changes and pull requests to submit focused, documented contributions. Include tests where appropriate.

---

**Learn by building. Validate by testing. Scale through engineering.**
