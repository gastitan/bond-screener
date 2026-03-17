1️⃣ Arquitectura del sistema

Arquitectura simple pero escalable.

                +----------------------+
                |  Scheduler / Runner  |
                |  (cron / worker)     |
                +----------+-----------+
                           |
                           v
+--------------------------------------------------+
|                Bond Radar Agent                  |
|                                                  |
|  +---------------+                               |
|  | Market Data   |<---- API Broker (PPI)         |
|  | Collector     |                               |
|  +-------+-------+                               |
|          |                                       |
|          v                                       |
|  +---------------+                               |
|  | Bond Analyzer |                               |
|  | (metrics)     |                               |
|  +-------+-------+                               |
|          |                                       |
|          v                                       |
|  +---------------+                               |
|  | Opportunity   |                               |
|  | Detector      |                               |
|  +-------+-------+                               |
|          |                                       |
|          v                                       |
|  +---------------+                               |
|  | Notification  |-----> Telegram / Push         |
|  | Service       |                               |
|  +---------------+                               |
|                                                  |
+--------------------------------------------------+

            |
            v

        SQLite / Postgres
        (histórico precios)

Este diseño permite:

cambiar broker

agregar IA después

agregar más estrategias

2️⃣ Módulos del sistema

Dividamos el proyecto en módulos claros.

1. Configuración

Archivo:

config/
settings.py

Define:

PPI_API_KEY
PPI_SECRET
ACCOUNT_NUMBER
TICKERS_TO_MONITOR
ALERT_THRESHOLDS
TELEGRAM_TOKEN
2. Broker Adapter

Abstrae la API del broker.

broker/
ppi_client.py

Funciones:

login()
get_current_price()
get_book()
get_historical_data()
estimate_bond()

Así si mañana cambias broker no rompes el sistema.

3. Market Data Collector

Se encarga de traer datos del mercado.

data/
market_collector.py

Responsabilidades:

traer precios actuales
traer book
guardar histórico
4. Storage

Persistencia simple.

storage/
database.py
bond_repository.py

Tabla ejemplo:

bond_prices

ticker
timestamp
price
volume
bid
ask

Esto permite análisis histórico.

5. Bond Analyzer

Calcula métricas.

analysis/
bond_analyzer.py

Calcula:

tir estimada
paridad
valor técnico
precio promedio histórico
percentiles
volatilidad
6. Opportunity Detector

Detecta oportunidades.

analysis/
opportunity_detector.py

Reglas ejemplo:

TIR > 9%
precio < percentil 20
paridad < 90
spread vs similares

Devuelve:

Opportunity object
7. Notification Service

Envía alertas.

notifications/
telegram_notifier.py

Mensaje tipo:

🚨 Opportunity detected

Ticker: YMCJO
Price: 84
TIR: 10.1%

Reason:
Price < historical percentile 15
8. Scheduler

Orquesta todo.

runner/
agent_runner.py

Flow:

collect market data
store data
analyze bonds
detect opportunities
send notifications
3️⃣ Etapas del proyecto (roadmap)
Fase 1 — MVP

Objetivo: detectar ON baratas.

✔ conexión API PPI ☑️
✔ traer precios ☑️
✔ reglas simples ☑️
✔ alertas Telegram ☑️

Tiempo estimado:

1 día

Fase 2 — inteligencia de mercado
✔ histórico precios
✔ percentiles
✔ volatilidad
✔ ranking diario
Fase 3 — agente inteligente
✔ comparar bonos similares
✔ detectar spreads
✔ análisis sectorial
Fase 4 — trading asistido
✔ sugerir orden
✔ presupuesto
✔ ejecutar orden opcional
4️⃣ Lista de tareas
Setup proyecto
crear repo
estructura carpetas
configuración entorno
Integración PPI
login
probar marketdata
probar estimate_bonds
Data ingestion
listar ON a monitorear
obtener precios
guardar histórico
Analyzer
calcular métricas
calcular percentiles
calcular spreads
Detector
definir reglas
generar objeto oportunidad
Notificaciones
crear bot telegram
enviar mensajes
Runner
scheduler
loop principal