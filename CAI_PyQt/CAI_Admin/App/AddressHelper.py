from PySide6.QtCore import Qt, QObject, Signal
from PySide6.QtWidgets import QComboBox, QLineEdit, QCompleter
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


class PHAddressController(QObject):
    """
    Reusable controller that attaches Philippine PSGC cascading dropdown logic
    to existing QComboBox and QLineEdit widgets in any UI class.
    """
    addressChanged = Signal(dict)

    def __init__(
        self,
        cmb_region: QComboBox,
        cmb_province: QComboBox,
        cmb_city_mun: QComboBox,
        cmb_barangay: QComboBox,
        txt_street: QLineEdit | None = None,
        parent: QObject | None = None,
    ):
        super().__init__(parent)
        self.cmb_region = cmb_region
        self.cmb_province = cmb_province
        self.cmb_city_mun = cmb_city_mun
        self.cmb_barangay = cmb_barangay
        self.txt_street = txt_street

        # Setup type-to-search on all dropdowns
        self._setup_searchable(self.cmb_region, "Select Region...")
        self._setup_searchable(self.cmb_province, "Select Province...")
        self._setup_searchable(self.cmb_city_mun, "Select City / Municipality...")
        self._setup_searchable(self.cmb_barangay, "Select Barangay...")

        if self.txt_street:
            self.txt_street.setPlaceholderText("House/Unit No., Street, Subdivision")

        # Connect signals
        self.cmb_region.currentIndexChanged.connect(self._on_region_changed)
        self.cmb_province.currentIndexChanged.connect(self._on_province_changed)
        self.cmb_city_mun.currentIndexChanged.connect(self._on_city_mun_changed)
        self.cmb_barangay.currentIndexChanged.connect(self._emit_change)

        if self.txt_street:
            self.txt_street.textChanged.connect(self._emit_change)

        self.load_regions()

    def _setup_searchable(self, combo: QComboBox, placeholder: str) -> None:
        combo.setEditable(True)
        combo.setInsertPolicy(QComboBox.NoInsert)
        # combo.lineEdit().setPlaceholderText(placeholder)
        combo.completer().setCompletionMode(QCompleter.PopupCompletion)
        combo.completer().setFilterMode(Qt.MatchContains)

    def load_regions(self) -> None:
        self.cmb_region.blockSignals(True)
        self.cmb_region.clear()
        self.cmb_region.addItem("", None)

        for reg in sorted(regions, key=lambda x: x.name):
            self.cmb_region.addItem(reg.name, reg)

        self.cmb_region.blockSignals(False)

    def _on_region_changed(self) -> None:
        self.cmb_province.blockSignals(True)
        self.cmb_province.clear()
        self.cmb_city_mun.clear()
        self.cmb_barangay.clear()

        reg = self.cmb_region.currentData()
        if not reg:
            self.cmb_province.blockSignals(False)
            self._emit_change()
            return

        reg_provinces = [p for p in provinces if getattr(p, "region", None) == reg.name]

        self.cmb_province.addItem("", None)
        if reg_provinces:
            self.cmb_province.setEnabled(True)
            for prov in sorted(reg_provinces, key=lambda x: x.name):
                self.cmb_province.addItem(prov.name, prov)
        else:
            self.cmb_province.addItem("N/A (Direct to City/Municipality)", "NO_PROVINCE")
            self.cmb_province.setCurrentIndex(1)
            self.cmb_province.setEnabled(False)
            self._load_cities_municipalities(region=reg)

        self.cmb_province.blockSignals(False)
        self._emit_change()

    def _on_province_changed(self) -> None:
        prov = self.cmb_province.currentData()
        if prov and prov != "NO_PROVINCE":
            self._load_cities_municipalities(province=prov)
        else:
            self.cmb_city_mun.clear()
            self.cmb_barangay.clear()
        self._emit_change()

    def _load_cities_municipalities(self, province=None, region=None) -> None:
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

    def _on_city_mun_changed(self) -> None:
        self.cmb_barangay.blockSignals(True)
        self.cmb_barangay.clear()
        self.cmb_barangay.addItem("", None)

        place = self.cmb_city_mun.currentData()
        if place:
            selected_province = getattr(place, "province", None)
            selected_region = getattr(place, "region", None)

            filtered_brgys = [
                b for b in barangays
                if get_city_or_mun_name(b) == place.name
                and getattr(b, "province", None) == selected_province
                and getattr(b, "region", None) == selected_region
            ]

            for brgy in sorted(filtered_brgys, key=lambda x: x.name):
                self.cmb_barangay.addItem(brgy.name, brgy)

        self.cmb_barangay.blockSignals(False)
        self._emit_change()

    def _emit_change(self) -> None:
        self.addressChanged.emit(self.get_address_data())

    # ------------------------------------------------------------------
    # Public Helper Methods for Any UI Class
    # ------------------------------------------------------------------

    def get_address_data(self) -> dict:
        """Returns structured address fields and formatted string."""
        brgy          = self.cmb_barangay.currentData()
        street        = self.txt_street.text().strip() if self.txt_street else ""
        barangay_name = self.cmb_barangay.currentText().strip()
        city_mun      = self.cmb_city_mun.currentText().strip()
        province      = "" if not self.cmb_province.isEnabled() else self.cmb_province.currentText().strip()
        region        = self.cmb_region.currentText().strip()

        parts        = [street, barangay_name, city_mun, province, region]
        full_address = ", ".join(p for p in parts if p)

        return {
            "street": street,
            "barangay": barangay_name,
            "city_municipality": city_mun,
            "province": province,
            "region": region,
            "psgc_id": getattr(brgy, "psgc_id", "") if brgy else "",
            "full_address": full_address,
        }

    def set_address(
        self,
        region: str = "",
        province: str = "",
        city_municipality: str = "",
        barangay: str = "",
        street: str = "",
    ) -> None:
        """Pre-fills the dropdowns and street field (e.g., when editing an existing record)."""
        self._select_combo_text(self.cmb_region, region)
        if province and self.cmb_province.isEnabled():
            self._select_combo_text(self.cmb_province, province)
        self._select_combo_text(self.cmb_city_mun, city_municipality)
        self._select_combo_text(self.cmb_barangay, barangay)
        if self.txt_street is not None:
            self.txt_street.setText(street)

    def clear(self) -> None:
        """Resets all fields back to empty."""
        self.cmb_region.setCurrentIndex(0)
        if self.txt_street is not None:
            self.txt_street.clear()

    @staticmethod
    def _select_combo_text(combo: QComboBox, text: str) -> None:
        if not text:
            return
        index = combo.findText(text, Qt.MatchFixedString)
        if index >= 0:
            combo.setCurrentIndex(index)

