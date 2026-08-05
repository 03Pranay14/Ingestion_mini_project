from __future__ import annotations

from typing import Dict, List

import pandas as pd
from pydantic import BaseModel, Field, ValidationError


class SalesRecord(BaseModel):
    transaction_id: int
    store_location: str
    sale_amount: float = Field(..., gt=0)
    is_discounted: bool


class DataIngestionPipeline:
    def __init__(self) -> None:
        self.ValidRecord: List[SalesRecord] = []
        self.corruptedRecord: List[Dict] = []
        self.err_logs: List = []

    def batch_process(self, data: List[Dict]) -> None:
        for i in data:
            try:
                record: SalesRecord = SalesRecord(**i)
                self.ValidRecord.append(record)
            except ValidationError as e:
                self.err_logs.append(e)
                self.corruptedRecord.append(i)

    def outbound(self, filename: str) -> None:
        df = pd.DataFrame([i.model_dump() for i in self.ValidRecord])
        df.to_csv(filename, index=False)


if __name__ == "__main__":
    from raw_data import dirty_batch

    clean = DataIngestionPipeline()
    clean.batch_process(dirty_batch)
    clean.outbound("Clean.csv")
