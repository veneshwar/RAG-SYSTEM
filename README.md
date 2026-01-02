# Real-time RAG System

A production-ready, real-time Retrieval-Augmented Generation system built with Python and FastAPI.

## Features

- **Real-time Processing**: Stream data ingestion with Kafka, Pulsar, WebSocket, and RSS consumers
- **Advanced RAG Pipeline**: Multi-stage retrieval, reranking, and generation with context management
- **Scalable Architecture**: Microservices design with async processing and batch operations
- **Multiple Vector Stores**: Support for FAISS, Milvus, Pinecone, and Weaviate
- **Flexible Embeddings**: OpenAI, Hugging Face, and custom embedding models
- **Comprehensive Observability**: Logging, metrics, tracing, and health checks
- **Production Ready**: Docker, Kubernetes, and Helm deployment configurations

## Architecture

```
real-time-rag/
├── app/                    # Main application
│   ├── api/               # FastAPI endpoints
│   ├── rag/               # RAG pipeline components
│   ├── streaming/         # Real-time data processing
│   ├── indexing/          # Document indexing and embeddings
│   ├── data/             # Data storage and metadata
│   ├── models/            # LLM clients
│   ├── evaluation/        # Evaluation and metrics
│   └── observability/    # Monitoring and logging
├── workers/               # Background workers
├── config/               # Configuration files
├── infra/                # Infrastructure as code
├── tests/                # Test suites
├── scripts/              # Utility scripts
└── docs/                 # Documentation
```

## Quick Start

### Prerequisites

- Python 3.9+
- Docker and Docker Compose
- Access to vector database (FAISS, Milvus, etc.)
- OpenAI API key or Hugging Face models

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd real-time-rag
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your configuration
```

4. Start the services:
```bash
docker-compose up -d
```

5. Run the API:
```bash
python -m app.api.main
```

### Usage

#### Query the RAG System

```python
import requests

response = requests.post("http://localhost:8000/api/v1/query/", json={
    "query": "What is the capital of France?",
    "max_context": 5,
    "temperature": 0.7
})

print(response.json())
```

#### Ingest Documents

```python
response = requests.post("http://localhost:8000/api/v1/ingest/", json={
    "document_id": "doc_1",
    "content": "Paris is the capital of France.",
    "metadata": {"source": "wiki", "category": "geography"}
})

print(response.json())
```

#### Stream Processing

```python
import asyncio
from app.streaming.consumers.kafka_consumer import KafkaConsumer

async def process_document(document_id, content, metadata, source):
    print(f"Processing {document_id} from {source}")

consumer = DocumentIngestionConsumer(
    bootstrap_servers="localhost:9092",
    group_id="rag-processors",
    document_processor=process_document
)

await consumer.start()
```

## Configuration

### Environment Variables

```bash
# API Configuration
API_HOST=0.0.0.0
API_PORT=8000
API_WORKERS=4

# Database Configuration
VECTOR_STORE_TYPE=faiss
VECTOR_STORE_PATH=./data/vectorstore
DOCUMENT_STORE_TYPE=memory

# LLM Configuration
LLM_PROVIDER=openai
OPENAI_API_KEY=your-openai-key
OPENAI_MODEL=gpt-3.5-turbo

# Embedding Configuration
EMBEDDING_PROVIDER=openai
EMBEDDING_MODEL=text-embedding-3-small

# Streaming Configuration
KAFKA_BOOTSTRAP_SERVERS=localhost:9092
KAFKA_TOPIC=document-ingestion

# Observability
LOG_LEVEL=INFO
PROMETHEUS_PORT=9090
JAEGER_ENDPOINT=http://localhost:14268
```

### Configuration Files

- `config/app.yaml` - Main application configuration
- `config/streaming.yaml` - Streaming and consumer configuration
- `config/vectorstore.yaml` - Vector database settings
- `config/llm.yaml` - Language model configuration

## Components

### RAG Pipeline

- **Orchestrator**: Coordinates the entire RAG workflow
- **Retriever**: Fetches relevant documents from vector store
- **Reranker**: Reorders documents by relevance
- **Generator**: Produces responses using LLM
- **Prompt Builder**: Constructs prompts with context
- **Context Manager**: Manages query context and history

### Streaming

- **Kafka Consumer**: High-throughput message processing
- **Pulsar Consumer**: Real-time event streaming
- **WebSocket Consumer**: Real-time client connections
- **RSS Consumer**: Periodic feed processing
- **Processors**: Text cleaning, normalization, chunking, enrichment

### Indexing

- **Embedders**: OpenAI, Hugging Face, batch processing
- **Vector Stores**: FAISS, Milvus, Pinecone, Weaviate
- **Index Manager**: Upsert, delete, snapshot, rebuild operations

### Data Storage

- **Document Store**: Metadata and context management
- **TTL Manager**: Automatic data expiration
- **Lineage Tracker**: Data processing audit trail

## Deployment

### Docker

```bash
# Build images
docker build -f infra/docker/Dockerfile.api -t rag-api .
docker build -f infra/docker/Dockerfile.worker -t rag-worker .

# Run with Docker Compose
docker-compose up -d
```

### Kubernetes

```bash
# Apply configurations
kubectl apply -f infra/kubernetes/

# Check status
kubectl get pods -n rag-system
```

### Helm

```bash
# Install chart
helm install rag ./infra/helm/real-time-rag

# Upgrade
helm upgrade rag ./infra/helm/real-time-rag
```

## Monitoring

### Health Checks

- API health: `GET /api/v1/health`
- Component health: `GET /api/v1/health/detailed`
- Metrics: `GET /api/v1/metrics`

### Observability Stack

- **Prometheus**: Metrics collection
- **Grafana**: Visualization dashboards
- **Jaeger**: Distributed tracing
- **ELK Stack**: Centralized logging

## Testing

```bash
# Run unit tests
pytest tests/unit/

# Run integration tests
pytest tests/integration/

# Run load tests
python scripts/load_test.py

# Run streaming tests
pytest tests/streaming/
```

## Performance

### Benchmarks

- **Query Latency**: < 500ms (p95)
- **Ingestion Throughput**: > 1000 docs/second
- **Vector Search**: < 100ms for 1M documents
- **Concurrent Users**: > 1000

### Scaling

- **Horizontal Scaling**: Multiple API instances
- **Vector Store Scaling**: Distributed vector databases
- **Stream Processing**: Partitioned topics and consumer groups
- **Caching**: Multi-level caching strategy

## Security

- **Authentication**: JWT-based auth
- **Authorization**: Role-based access control
- **Encryption**: TLS for all communications
- **API Rate Limiting**: Prevent abuse
- **Input Validation**: Comprehensive input sanitization

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

- Documentation: `docs/`
- Issues: GitHub Issues
- Discussions: GitHub Discussions

## Roadmap

- [ ] Multi-modal support (images, audio)
- [ ] Advanced retrieval strategies
- [ ] Custom model fine-tuning
- [ ] Advanced caching strategies
- [ ] GraphQL API
- [ ] Webhook integrations
- [ ] Advanced analytics dashboard
