# Community Public Health Dashboard

A learning project that builds a public health dashboard for exploring
community-level health data. It pulls data from the CDC PLACES API
(Socrata), stores it in a Supabase (Postgres) database, presents it through
a Streamlit frontend, and uses the Anthropic API to generate narrative
insights about the data.

## Stack

- **Python** - core language
- **Streamlit** - frontend
- **Supabase (Postgres)** - database, accessed via `supabase-py`
- **CDC PLACES API** - data source (Socrata API)
- **Anthropic API** - AI-generated narrative insights

## Project Structure

```
/etl          - scripts for fetching CDC PLACES data and loading into Supabase
/app          - the Streamlit app
/notebooks    - exploratory Jupyter notebooks (not for production code)
```

## Setup

1. Clone the repo:
   ```
   git clone <repo-url>
   cd "Health Interface"
   ```

2. Create and activate a virtual environment:
   ```
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Copy `.env.example` to `.env` and fill in real values:
   ```
   cp .env.example .env
   ```

## Project Status

- [x] Repo scaffolding and folder structure
- [ ] ETL: fetch data from CDC PLACES API
- [ ] ETL: load data into Supabase
- [ ] Streamlit app: basic layout
- [ ] Streamlit app: data visualizations
- [ ] Anthropic API: narrative insights
