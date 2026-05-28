import io
import uuid
from typing import Optional

import pandas as pd

_sessions: dict[str, str] = {}


def process_csv(content: bytes) -> tuple[str, str]:
    df = pd.read_csv(io.BytesIO(content))

    lines = [
        f"Dimensões: {df.shape[0]} linhas × {df.shape[1]} colunas",
        f"Colunas: {', '.join(df.columns.tolist())}",
        "",
        "Tipos de dados:",
    ]
    for col, dtype in df.dtypes.items():
        lines.append(f"  - {col}: {dtype}")

    lines += ["", "Primeiras 5 linhas:"]
    lines.append(df.head(5).to_string(index=False))

    numeric_cols = df.select_dtypes(include="number")
    if not numeric_cols.empty:
        lines += ["", "Estatísticas das colunas numéricas:"]
        lines.append(numeric_cols.describe().round(4).to_string())

    for candidate in ["class", "Class", "CLASS", "label", "Label", "target", "Target"]:
        if candidate in df.columns:
            lines += ["", f"Distribuição da coluna '{candidate}':"]
            lines.append(df[candidate].value_counts().to_string())
            break

    summary = "\n".join(lines)
    session_id = str(uuid.uuid4())
    _sessions[session_id] = summary
    return session_id, summary


def get_csv_context(session_id: str) -> Optional[str]:
    return _sessions.get(session_id)
