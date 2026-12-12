import sys
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication, QWidget, QFormLayout, QComboBox, 
    QLineEdit, QPushButton, QCompleter
)
from barangay import regions, provinces, cities, municipalities, barangays


def get_city_or_mun_name(record) -> str | None:
    """Extracts the city/municipality name across all PSGC city classifications."""
    for attr in (
        "municipality",
        "component_city",
        "highly_urbanized_city",
        "independent_component_city",
        "submunicipality",
    ):
        val = getattr(record, attr, None)
        if val:
            return val
    return None


class PHAddressWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Philippine Address Selector")
        self.resize(450, 260)

        layout = QFormLayout(self)

        # Create searchable dropdowns
        self.cmb_region = self.create_searchable_combo("Select Region...")
        self.cmb_province = self.create_searchable_combo("Select Province / District...")
        self.cmb_city_mun = self.create_searchable_combo("Select City / Municipality...")
        self.cmb_barangay = self.create_searchable_combo("Select Barangay...")

        self.txt_street = QLineEdit()
        self.txt_street.setPlaceholderText("House/Unit No., Block/Lot, Street, Subdivision")

        self.btn_save = QPushButton("Get Selected Address")
        self.btn_save.clicked.connect(self.print_address)

        layout.addRow("Region:", self.cmb_region)
        layout.addRow("Province:", self.cmb_province)
        layout.addRow("City / Municipality:", self.cmb_city_mun)
        layout.addRow("Barangay:", self.cmb_barangay)
        layout.addRow("Street Details:", self.txt_street)
        layout.addRow("", self.btn_save)

        # Connect signals for cascading updates
        self.cmb_region.currentIndexChanged.connect(self.on_region_changed)
        self.cmb_province.currentIndexChanged.connect(self.on_province_changed)
        self.cmb_city_mun.currentIndexChanged.connect(self.on_city_mun_changed)

        self.load_regions()

    def create_searchable_combo(self, placeholder: str) -> QComboBox:
        combo = QComboBox()
        combo.setEditable(True)
        combo.setInsertPolicy(QComboBox.NoInsert)
        combo.lineEdit().setPlaceholderText(placeholder)
        combo.completer().setCompletionMode(QCompleter.PopupCompletion)
        combo.completer().setFilterMode(Qt.MatchContains)
        return combo

    def load_regions(self):
        self.cmb_region.blockSignals(True)
        self.cmb_region.clear()
        self.cmb_region.addItem("", None)

        for reg in sorted(regions, key=lambda x: x.name):
            self.cmb_region.addItem(reg.name, reg)

        self.cmb_region.blockSignals(False)

    def on_region_changed(self):
        self.cmb_province.blockSignals(True)
        self.cmb_province.clear()
        self.cmb_city_mun.clear()
        self.cmb_barangay.clear()

        reg = self.cmb_region.currentData()
        if not reg:
            self.cmb_province.blockSignals(False)
            return

        # Match provinces by resolved region name
        reg_provinces = [p for p in provinces if getattr(p, "region", None) == reg.name]

        self.cmb_province.addItem("", None)
        if reg_provinces:
            self.cmb_province.setEnabled(True)
            for prov in sorted(reg_provinces, key=lambda x: x.name):
                self.cmb_province.addItem(prov.name, prov)
        else:
            # Handle regions without provinces (e.g., NCR)
            self.cmb_province.addItem("N/A (Direct to City/Municipality)", "NO_PROVINCE")
            self.cmb_province.setCurrentIndex(1)
            self.cmb_province.setEnabled(False)
            self.load_cities_municipalities(region=reg)

        self.cmb_province.blockSignals(False)

    def on_province_changed(self):
        prov = self.cmb_province.currentData()
        if prov and prov != "NO_PROVINCE":
            self.load_cities_municipalities(province=prov)

    def load_cities_municipalities(self, province=None, region=None):
        self.cmb_city_mun.blockSignals(True)
        self.cmb_city_mun.clear()
        self.cmb_barangay.clear()
        self.cmb_city_mun.addItem("", None)

        all_places = list(cities) + list(municipalities)

        if province:
            filtered = [c for c in all_places if getattr(c, "province", None) == province.name]
        elif region:
            filtered = [c for c in all_places if getattr(c, "region", None) == region.name]
        else:
            filtered = []

        for place in sorted(filtered, key=lambda x: x.name):
            self.cmb_city_mun.addItem(place.name, place)

        self.cmb_city_mun.blockSignals(False)

    def on_city_mun_changed(self):
        self.cmb_barangay.blockSignals(True)
        self.cmb_barangay.clear()
        self.cmb_barangay.addItem("", None)

        place = self.cmb_city_mun.currentData()
        if place:
            selected_province = getattr(place, "province", None)
            selected_region = getattr(place, "region", None)

            # Match barangays by city/municipality name AND parent province/region
            # (prevents duplicate names like "San Jose" in different provinces)
            filtered_brgys = [
                b for b in barangays
                if get_city_or_mun_name(b) == place.name
                and getattr(b, "province", None) == selected_province
                and getattr(b, "region", None) == selected_region
            ]

            for brgy in sorted(filtered_brgys, key=lambda x: x.name):
                self.cmb_barangay.addItem(brgy.name, brgy)

        self.cmb_barangay.blockSignals(False)

    def print_address(self):
        brgy = self.cmb_barangay.currentData()
        parts = [
            self.txt_street.text().strip(),
            self.cmb_barangay.currentText().strip(),
            self.cmb_city_mun.currentText().strip(),
            "" if not self.cmb_province.isEnabled() else self.cmb_province.currentText().strip(),
            self.cmb_region.currentText().strip(),
        ]
        full_address = ", ".join(p for p in parts if p)
        psgc_code = getattr(brgy, "psgc_id", "N/A") if brgy else "N/A"
        print(f"Selected Address: {full_address} (PSGC: {psgc_code})")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PHAddressWidget()
    window.show()
    sys.exit(app.exec())
