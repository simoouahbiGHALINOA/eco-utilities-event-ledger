"""Run a synthetic utility-reading ledger example."""

import gc
import os
from tempfile import mkstemp

from . import EcoUtilitiesEventLedgerStore


def main() -> None:
    descriptor, database = mkstemp(suffix=".sqlite")
    os.close(descriptor)
    try:
        store = EcoUtilitiesEventLedgerStore(database)
        record = store.append({"kind": "utility-reading", "status": "active"})
        print(record)
        print(f"verified={store.verify()}")
    finally:
        gc.collect()
        if os.path.exists(database):
            os.unlink(database)


if __name__ == "__main__":
    main()
