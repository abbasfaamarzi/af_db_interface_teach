import os
from datetime import datetime
from typing import Dict, Any
import pandas as pd

from af_db_teach import Model
from af_json_teach import VersionedExport


class AFdbInterFace(Model, VersionedExport):
    def __init__(self, db_path="library.db", metadata_file="af_metadata.json"):
        Model.__init__(self, db_path)
        VersionedExport.__init__(self, metadata_file)

    def get_data_for_hash(self) -> Dict[str, Any]:
        """پیاده‌سازی متد انتزاعی از VersionedExport"""
        return self.db_deeep_interface()

    def excel_show(self, prefix="export", folder="."):
        """ساخت فایل اکسل در صورت تغییر داده‌ها (با نام شامل زمان)"""
        if not self.check_update():
            print("⏭️ داده‌ها تغییری نکرده‌اند. خروجی جدید ساخته نشد.")
            return None

        all_data = self.db_deeep_interface()
        if not all_data:
            print("⚠️ هیچ جدولی در دیتابیس وجود ندارد.")
            return None

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{prefix}_{timestamp}.xlsx"
        filepath = os.path.join(folder, filename)
        os.makedirs(folder, exist_ok=True)

        with pd.ExcelWriter(filepath, engine='openpyxl') as writer:
            for sheet_name, rows in all_data.items():
                if rows:
                    df = pd.DataFrame(rows)
                    df.to_excel(writer, sheet_name=sheet_name, index=False)
                else:
                    pd.DataFrame().to_excel(writer, sheet_name=sheet_name, index=False)

        self.update_version()
        print(f"✅ فایل اکسل جدید ساخته شد: {filepath}")
        return filepath