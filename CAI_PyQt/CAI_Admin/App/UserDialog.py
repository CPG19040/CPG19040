import re, psycopg2
from passlib.hash import bcrypt

from PySide6.QtWidgets import QApplication, QDialog
from PySide6.QtGui import QImage, QPixmap, QStandardItemModel, QStandardItem
from PySide6.QtCore import QSettings, Qt

from App.AddressHelper import PHAddressController
from App.FormAddNewUser import Ui_AddNewUserDialog
from App.FormEditUser import Ui_EditUserDialog
from App.Tools import CustomMessageBox
from App.Style import Light_Theme, Dark_Theme
from App.Logger import setup_logger


class Staff:

    def __init__(self):
        self.db_tools = QApplication.instance().db_tools
        self.util     = QApplication.instance().utility
        self.logger   = setup_logger("CAI_System", "admin_activity.log")

    def count(self):
        sql = """
            SELECT
                COUNT(*)
            FROM
                cai.tbl_staff_info a, cai.tbl_staff_positions b
            WHERE
                a.positionid = b.position_id AND
                b.position_name = 'Teacher';
        """
        record = self.db_tools.fetch_all(sql)

        count = 0

        if record:
            count = record[0]['count']

        return count

    def get_userid(self, school_id):
        sql = """
                SELECT user_id
                FROM cai.tbl_staff_info
                WHERE school_id = %s
            """

        cursor, conn = self.db_tools.retrieve_records(sql, (school_id,))
        userid = None

        if cursor:
            row = cursor.fetchone()

            if row:
                userid = row[0]

        if conn: conn.close()

        return userid

    def get_user_profile_pic(self, school_id, size:int=30):
        sql = """
                SELECT profile_pic
                FROM cai.tbl_staff_info
                WHERE school_id = %s
            """

        cursor, conn = self.db_tools.retrieve_records(sql, (school_id,))
        pic = None

        if cursor:
            record = cursor.fetchone()
            if record and record[0]:
                image = QImage.fromData(bytes(record[0]))
                if not image.isNull():
                    pixmap = QPixmap.fromImage(image)
                    pic = self.util.makeCircularPixmap(pixmap, size)

            cursor.close()
            conn.close()
            return pic

        if conn: conn.close()
        return pic

    def get_user_info(self, school_id):
        sql = """
                SELECT
                    user_id
                    ,school_id
                    ,firstname
                    ,middlename
                    ,lastname
                    ,username
                    ,positionid
                    ,profile_pic
                    ,contact_person
                    ,contact_number
                    ,street_address
                    ,barangay
                    ,city_mun
                    ,province
                    ,region
                    ,psgc_id
                    ,new_user
                FROM cai.tbl_staff_info
                WHERE school_id = %s
            """

        record = self.db_tools.fetch_all(sql, (school_id,))
        row = dict()

        if record:
            row = record[0]

        return row

    def get_user_model(self, text:str = ''):
        sql  = 'SELECT\n'
        sql += '    A.profile_pic AS " ",\n'
        sql += '    A.school_id AS "School ID",\n'
        sql += '    A.firstname AS "First Name",\n'
        sql += '    A.middlename AS "Middle Name",\n'
        sql += '    A.lastname AS "Last Name",\n'
        sql += '    A.username AS "Username",\n'
        sql += '    B.position_name AS "Position",\n'
        sql += '    A.contact_person AS "Contact Person",\n'
        sql += '    A.contact_number AS "Contact Number"\n'
        sql += 'FROM cai.tbl_staff_info A\n'
        sql += 'LEFT JOIN cai.tbl_staff_positions B\n'
        sql += 'ON A.positionid = B.position_id\n'
        sql += 'WHERE 1 = 1\n'

        params = []

        if text:
            sql += '    AND (\n'
            sql += '        A.school_id ILIKE %s OR\n'
            sql += '        A.firstname ILIKE %s OR\n'
            sql += '        A.middlename ILIKE %s OR\n'
            sql += '        A.lastname ILIKE %s OR\n'
            sql += '        A.username ILIKE %s OR\n'
            sql += '        B.position_name ILIKE %s OR\n'
            sql += '        A.contact_person ILIKE %s OR\n'
            sql += '        A.contact_number ILIKE %s\n'
            sql += '    )\n'

            # Append the search term 3 times to match the 3 placeholders
            search_term = f"%{text}%"
            params.extend([search_term, search_term, search_term, search_term, search_term, search_term, search_term, search_term])

        sql += 'ORDER BY lastname, firstname\n'

        try:

            conn = self.db_tools.get_connection()
            conn.autocommit = False

            with conn.cursor() as cursor:
                cursor.execute(sql, tuple(params))
                headers = [desc[0] for desc in cursor.description]
                records = cursor.fetchall()
                model   = QStandardItemModel(len(records), len(headers))
                model.setHorizontalHeaderLabels(headers)

                for row_idx, row_data in enumerate(records):

                    for col_idx, value in enumerate(row_data):
                        item = QStandardItem()

                        # Column index 0 is "profile_pic"
                        if col_idx == 0:
                            if value:
                                pixmap = QPixmap()
                                if isinstance(value, (bytes, bytearray, memoryview)):
                                    pixmap.loadFromData(bytes(value))
                                else:
                                    pixmap.load(str(value))

                                if not pixmap.isNull():
                                    scaled = self.util.makeCircularPixmap(pixmap, 36)
                                    item.setData(scaled, Qt.ItemDataRole.DecorationRole)
                        else:
                            item.setText(str(value) if value is not None else "")

                        item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)
                        model.setItem(row_idx, col_idx, item)

                return model

        except Exception as e:
            self.logger.error(f"Database Error: {str(e)}")

        finally:
            if conn:
                conn.close()

        return None

    def archive_and_delete_staff(self, user:dict, staff_id):
        """
        Args:
            user (dict): The person performing the arhive.
            staff_id: The school_id of the person to be archived.
        """
        conn = None
        cur = None

        try:
            conn = self.db_tools.get_connection()
            cur = conn.cursor()

            sql  = "WITH moved_rows AS (\n"
            sql += "    DELETE FROM cai.tbl_staff_info\n"
            sql += "    WHERE school_id = %s\n"
            sql += "    RETURNING *\n"
            sql += ")\n"
            sql += "INSERT INTO cai.tbl_staff_info_archive (\n"
            sql += "    user_id, school_id, firstname, middlename, lastname, \n"
            sql += "    username, password, profile_pic, new_user, archived_by \n"
            sql += ")\n"
            sql += "SELECT \n"
            sql += "    user_id, school_id, firstname, middlename, lastname, \n"
            sql += "    username, password, profile_pic, new_user, %s \n"
            sql += "FROM moved_rows"

            userid = self.get_userid(user["school_id"])
            cur.execute(sql, (staff_id, userid))

            actionStr = f"Deleted user ({staff_id})"
            sql  = "INSERT INTO cai.tbl_audit_trail(user_id, username, action)\n"
            sql += "VALUES (%s, %s, %s);\n"
            cur.execute(sql, (user["school_id"], user["username"], actionStr))

            conn.commit()

            print(f"Staff {staff_id} successfully archived and removed.")

        except Exception as e:
            if conn:
                conn.rollback() # Undo everything if an error occurs
            print(f"Transaction failed: {e}")

        finally:
            if cur: cur.close()
            if conn: conn.close()



class AddUserDialog(QDialog, Ui_AddNewUserDialog):
    RESIZE_MARGIN = 8

    def __init__(self, user:dict):
        super().__init__()
        self.setupUi(self)

        # Remove OS default window frame
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.setMouseTracking(True)

        combo_boxes = [
            self.comboBox_position,
            self.comboBox_Region,
            self.comboBox_Province,
            self.comboBox_City,
            self.comboBox_Barangay
        ]

        for cmb in combo_boxes:
            cmb.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
            cmb.wheelEvent = lambda event: event.ignore()

        self.btnMinimize.clicked.connect(self.showMinimized)
        self.btnClose.clicked.connect(self.reject)

        self.app_settings = QSettings("CAI_System", "CAI_Admin_AppSettings")
        self.is_dark_mode = self.app_settings.value("dark_mode", False, type=bool)

        if self.is_dark_mode:
            self.setStyleSheet(Dark_Theme.user_add_dialog)
        else:
            self.setStyleSheet(Light_Theme.user_add_dialog)

        self.db_tools = QApplication.instance().db_tools
        self.util     = QApplication.instance().utility
        self.staff    = Staff()
        self.setup_ui_elements()

        self.profile_pic = None
        self.binaryImage = None

        self.txtContactNum.textChanged.connect(lambda: self.util.format_as_you_type(self.txtContactNum))

        self.btnUploadPhoto.clicked.connect(self.update_photo)
        self.btnSave.clicked.connect(lambda: self.register_user(user))
        self.btnCancel.clicked.connect(self.reject)

        self.address_ctrl = PHAddressController(
            cmb_region=self.comboBox_Region,
            cmb_province=self.comboBox_Province,
            cmb_city_mun=self.comboBox_City,
            cmb_barangay=self.comboBox_Barangay,
            txt_street=self.txtStreet,
            parent=self,
        )

    def _get_resize_edge(self, pos):
        """Determine which edge or corner the mouse is over based on RESIZE_MARGIN."""
        rect = self.rect()
        x, y = pos.x(), pos.y()
        w, h = rect.width(), rect.height()

        edge = None

        # Horizontal edges
        if x <= self.RESIZE_MARGIN:
            edge = Qt.Edge.LeftEdge
        elif x >= w - self.RESIZE_MARGIN:
            edge = Qt.Edge.RightEdge

        # Vertical edges
        if y <= self.RESIZE_MARGIN:
            if edge is None:
                edge = Qt.Edge.TopEdge
            else:
                edge |= Qt.Edge.TopEdge
        elif y >= h - self.RESIZE_MARGIN:
            if edge is None:
                edge = Qt.Edge.BottomEdge
            else:
                edge |= Qt.Edge.BottomEdge

        return edge

    def _update_cursor_shape(self, edge):
        """Update cursor appearance depending on the active resize edge/corner."""
        if edge == (Qt.Edge.TopEdge | Qt.Edge.LeftEdge) or edge == (Qt.Edge.BottomEdge | Qt.Edge.RightEdge):
            self.setCursor(Qt.CursorShape.SizeFDiagCursor)
        elif edge == (Qt.Edge.TopEdge | Qt.Edge.RightEdge) or edge == (Qt.Edge.BottomEdge | Qt.Edge.LeftEdge):
            self.setCursor(Qt.CursorShape.SizeBDiagCursor)
        elif edge and (edge & (Qt.Edge.LeftEdge | Qt.Edge.RightEdge)) and not (edge & (Qt.Edge.TopEdge | Qt.Edge.BottomEdge)):
            self.setCursor(Qt.CursorShape.SizeHorCursor)
        elif edge and (edge & (Qt.Edge.TopEdge | Qt.Edge.BottomEdge)) and not (edge & (Qt.Edge.LeftEdge | Qt.Edge.RightEdge)):
            self.setCursor(Qt.CursorShape.SizeVerCursor)
        else:
            self.setCursor(Qt.CursorShape.ArrowCursor)

    def mouseMoveEvent(self, event):
        pos = event.position().toPoint()
        edge = self._get_resize_edge(pos)
        self._update_cursor_shape(edge)
        super().mouseMoveEvent(event)

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            pos = event.position().toPoint()
            edge = self._get_resize_edge(pos)

            # 1. If clicking near any edge/corner, resize the window
            if edge:
                self.windowHandle().startSystemResize(edge)
                event.accept()
                return

            # 2. If clicking inside the custom header, move the window
            if self.frame_header.geometry().contains(pos):
                self.windowHandle().startSystemMove()
                event.accept()
                return

        super().mousePressEvent(event)

    def setup_ui_elements(self):
        sql = "SELECT\n"
        sql += "    position_id\n"
        sql += "    ,position_name\n"
        sql += "FROM cai.tbl_staff_positions\n"
        sql += "ORDER BY position_id ASC"
        self.util.populate_pulldown(self.comboBox_position, sql, add_empty=True)

    def update_photo(self):
        self.profile_pic, self.binaryImage = self.util.browsePhoto(self, self.label_profile_pic.width(), self.label_profile_pic.height())

        if self.profile_pic:
            w = self.label_profile_pic.width()
            self.label_profile_pic.setPixmap(self.util.makeCircularPixmap(self.profile_pic, w))

    def register_user(self, user:dict):
        # Collect data
        data = {
            "fname": self.lineEdit_firstname.text().strip(),
            "mname": self.lineEdit_middlename.text().strip(),
            "lname": self.lineEdit_lastname.text().strip(),
            "uname": self.lineEdit_username.text().strip(),
            "pwd": self.lineEdit_password.text(),
            "pos": self.comboBox_position.currentData(),
            "contact_person": self.txtContactPerson.text().strip(),
            "contact_number": self.txtContactNum.text().strip()
        }

        # Basic Validation: Required Fields
        required_fields = ["fname", "lname", "uname", "pwd"]
        if not all(data[field] for field in required_fields):
            CustomMessageBox.warning(self, "Validation Failed", "All fields except Middle Name are required.")
            return

        # Format Validation: Names (No numbers allowed)
        name_regex = r"^[a-zA-Z\s.-]+$"
        if not re.match(name_regex, data["fname"]) or not re.match(name_regex, data["lname"]):
            CustomMessageBox.warning(self, "Validation Failed", "Names should only contain letters.")
            return

        # Format Validation: Password Strength
        if len(data["pwd"]) < 6:
            CustomMessageBox.warning(self, "Validation Failed", "Password must be at least 6 characters long.")
            return

        # Database Validation: Duplicate Username
        check_query = "SELECT COUNT(*) FROM cai.tbl_staff_info WHERE username = %s"
        exists = self.db_tools.fetch_all(check_query, (data["uname"],))
        if exists and exists[0]['count'] > 0:
            CustomMessageBox.warning(self, "Validation Failed", f"Username '{data['uname']}' is already taken.")
            return

        addr = self.address_ctrl.get_address_data()

        # Proceed to Registration
        try:
            sql = """
                INSERT INTO cai.tbl_staff_info(
                    school_id
                    ,firstname
                    ,middlename
                    ,lastname
                    ,username
                    ,password
                    ,positionid
                    ,profile_pic
                    ,contact_person
                    ,contact_number
                    ,street_address
                    ,barangay
                    ,city_mun
                    ,province
                    ,region
                    ,psgc_id
                )
                VALUES (
                    to_char(CURRENT_DATE, 'YYYY') || '-' || lpad(nextval('cai.staff_id_seq')::text, 4, '0') || '-STA',
                    %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s);
            """

            self.db_tools.execute_query(sql, (
                data["fname"],
                data["mname"],
                data["lname"],
                data["uname"],
                bcrypt.hash(data["pwd"]),
                data["pos"],
                psycopg2.Binary(self.binaryImage) if self.binaryImage else None,
                data["contact_person"],
                data["contact_number"],
                addr['street'],
                addr['barangay'],
                addr['city_municipality'],
                addr['province'],
                addr['region'],
                addr['psgc_id']
            ))

            actionStr = f"Added a staff: {data['lname']}, {data['fname']} as {self.comboBox_position.currentText()}"
            sql  = "INSERT INTO cai.tbl_audit_trail(user_id, username, action)\n"
            sql += "VALUES (%s, %s, %s);\n"
            self.db_tools.execute_query(sql, (user["school_id"], user["username"], actionStr))

            self.accept()

        except Exception as e:
            CustomMessageBox.critical(self, "Database Error", f"Failed to register user: {str(e)}")





class EditUserDialog(QDialog, Ui_EditUserDialog):
    RESIZE_MARGIN = 8

    def __init__(self, user:dict, school_id, mode=1):
        """
        Args:
            user (dict): The current user
            mode (int):
            1. User is updating his/her information.
            2. User is updating the information of other user.
        """
        super().__init__()
        self.setupUi(self)

        # Remove OS default window frame
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.setMouseTracking(True)

        combo_boxes = [
            self.comboBox_position,
            self.comboBox_Region,
            self.comboBox_Province,
            self.comboBox_City,
            self.comboBox_Barangay
        ]

        for cmb in combo_boxes:
            cmb.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
            cmb.wheelEvent = lambda event: event.ignore()

        self.btnMinimize.clicked.connect(self.showMinimized)
        self.btnClose.clicked.connect(self.reject)

        self.app_settings = QSettings("CAI_System", "CAI_Admin_AppSettings")
        self.is_dark_mode = self.app_settings.value("dark_mode", False, type=bool)

        if self.is_dark_mode:
            self.setStyleSheet(Dark_Theme.user_info_dialog)
        else:
            self.setStyleSheet(Light_Theme.user_info_dialog)

        self.db_tools = QApplication.instance().db_tools
        self.util     = QApplication.instance().utility
        self.staff    = Staff()

        sql = "SELECT\n"
        sql += "    position_id\n"
        sql += "    ,position_name\n"
        sql += "FROM cai.tbl_staff_positions\n"
        sql += "ORDER BY position_id ASC"
        self.util.populate_pulldown(self.comboBox_position, sql)

        self.binaryImage = None
        self.user        = user
        self.mode        = mode
        self.school_id   = school_id
        self.profile_pic = self.staff.get_user_profile_pic(self.school_id, self.label_profile_pic.width())
        self.userObj     = self.staff.get_user_info(self.school_id)

        if self.userObj:
            self.lineEdit_firstname.setText(self.userObj.get('firstname', ''))
            self.lineEdit_middlename.setText(self.userObj.get('middlename', ''))
            self.lineEdit_lastname.setText(self.userObj.get('lastname', ''))
            self.lineEdit_username.setText(self.userObj.get('username', ''))
            self.txtContactPerson.setText(self.userObj.get('contact_person', ''))
            self.txtContactNum.setText(self.userObj.get('contact_number', ''))

            self.address_ctrl = PHAddressController(
                cmb_region=self.comboBox_Region,
                cmb_province=self.comboBox_Province,
                cmb_city_mun=self.comboBox_City,
                cmb_barangay=self.comboBox_Barangay,
                txt_street=self.txtStreet,
                parent=self,
            )
            
            self.address_ctrl.set_address(
                self.userObj.get('region', ''),
                self.userObj.get('province', ''),
                self.userObj.get('city_mun', ''),
                self.userObj.get('barangay', ''),
                self.userObj.get('street_address', '')
            )

            sec_index = self.comboBox_position.findData(self.userObj.get('positionid', ''))
            if sec_index != -1:
                self.comboBox_position.setCurrentIndex(sec_index)

        if self.profile_pic:
            self.label_profile_pic.setPixmap(self.profile_pic)

        self.txtContactNum.textChanged.connect(lambda: self.util.format_as_you_type(self.txtContactNum))
        

        self.btnUploadPhoto.clicked.connect(self.update_photo)
        self.btnUpdate.clicked.connect(self.update_user)
        self.btnCancel.clicked.connect(self.reject)

    def _get_resize_edge(self, pos):
        """Determine which edge or corner the mouse is over based on RESIZE_MARGIN."""
        rect = self.rect()
        x, y = pos.x(), pos.y()
        w, h = rect.width(), rect.height()

        edge = None

        # Horizontal edges
        if x <= self.RESIZE_MARGIN:
            edge = Qt.Edge.LeftEdge
        elif x >= w - self.RESIZE_MARGIN:
            edge = Qt.Edge.RightEdge

        # Vertical edges
        if y <= self.RESIZE_MARGIN:
            if edge is None:
                edge = Qt.Edge.TopEdge
            else:
                edge |= Qt.Edge.TopEdge
        elif y >= h - self.RESIZE_MARGIN:
            if edge is None:
                edge = Qt.Edge.BottomEdge
            else:
                edge |= Qt.Edge.BottomEdge

        return edge

    def _update_cursor_shape(self, edge):
        """Update cursor appearance depending on the active resize edge/corner."""
        if edge == (Qt.Edge.TopEdge | Qt.Edge.LeftEdge) or edge == (Qt.Edge.BottomEdge | Qt.Edge.RightEdge):
            self.setCursor(Qt.CursorShape.SizeFDiagCursor)
        elif edge == (Qt.Edge.TopEdge | Qt.Edge.RightEdge) or edge == (Qt.Edge.BottomEdge | Qt.Edge.LeftEdge):
            self.setCursor(Qt.CursorShape.SizeBDiagCursor)
        elif edge and (edge & (Qt.Edge.LeftEdge | Qt.Edge.RightEdge)) and not (edge & (Qt.Edge.TopEdge | Qt.Edge.BottomEdge)):
            self.setCursor(Qt.CursorShape.SizeHorCursor)
        elif edge and (edge & (Qt.Edge.TopEdge | Qt.Edge.BottomEdge)) and not (edge & (Qt.Edge.LeftEdge | Qt.Edge.RightEdge)):
            self.setCursor(Qt.CursorShape.SizeVerCursor)
        else:
            self.setCursor(Qt.CursorShape.ArrowCursor)

    def mouseMoveEvent(self, event):
        pos = event.position().toPoint()
        edge = self._get_resize_edge(pos)
        self._update_cursor_shape(edge)
        super().mouseMoveEvent(event)

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            pos = event.position().toPoint()
            edge = self._get_resize_edge(pos)

            # 1. If clicking near any edge/corner, resize the window
            if edge:
                self.windowHandle().startSystemResize(edge)
                event.accept()
                return

            # 2. If clicking inside the custom header, move the window
            if self.frame_header.geometry().contains(pos):
                self.windowHandle().startSystemMove()
                event.accept()
                return

        super().mousePressEvent(event)

    def update_photo(self):
        self.profile_pic, self.binaryImage = self.util.browsePhoto(self, self.label_profile_pic.width(), self.label_profile_pic.height())

        if self.profile_pic:
            w = self.label_profile_pic.width()
            self.label_profile_pic.setPixmap(self.util.makeCircularPixmap(self.profile_pic, w))

    def update_user(self):
        if self.mode == 1:
            reply = CustomMessageBox.question(
                self, "Profile Update",
                "Changing your profile requires a logout. Do you want to continue?"
            )

            if reply == CustomMessageBox.No:
                return

        # 1. Collect data
        ui_data = {
            "fname": self.lineEdit_firstname.text().strip(),
            "mname": self.lineEdit_middlename.text().strip(),
            "lname": self.lineEdit_lastname.text().strip(),
            "uname": self.lineEdit_username.text().strip(),
            "pwd": self.lineEdit_password.text(),
            "pos": self.comboBox_position.currentData(),
            "contact_person": self.txtContactPerson.text().strip(),
            "contact_number": self.txtContactNum.text().strip()
        }

        # 2. Basic Validation: Required Fields
        required_fields = ["fname", "lname", "uname"]
        if not all(ui_data[field] for field in required_fields):
            CustomMessageBox.warning(self, "Validation Failed", "All fields except Middle Name are required.")
            return

        # 3. Format Validation: Names (No numbers allowed)
        name_regex = r"^[a-zA-Z\s.-]+$"
        if not re.match(name_regex, ui_data["fname"]) or not re.match(name_regex, ui_data["lname"]):
            CustomMessageBox.warning(self, "Validation Failed", "Names should only contain letters.")
            return

        # 4. Format Validation: Password Strength
        if ui_data["pwd"] and len(ui_data["pwd"]) < 6:
            CustomMessageBox.warning(self, "Validation Failed", "Password must be at least 6 characters long.")
            return

        # 5. Database Validation: Duplicate Username
        if self.userObj["username"] != ui_data["uname"]: # When changes in username is done.
            check_query = "SELECT COUNT(*) FROM cai.tbl_staff_info WHERE username = %s"
            exists = self.db_tools.fetch_all(check_query, (ui_data["uname"],))

            if exists and exists[0]['count'] > 0:
                CustomMessageBox.warning(self, "Validation Failed", f"Username '{ui_data['uname']}' is already taken.")
                return

        addr = self.address_ctrl.get_address_data()

        # 6. Proceed to Registration
        try:
            sql  = 'UPDATE cai.tbl_staff_info\n'
            sql += "SET\n"
            sql += '    firstname = %s\n'
            sql += '    ,middlename = %s\n'
            sql += '    ,lastname = %s\n'

            params = [
                ui_data["fname"],
                ui_data["mname"],
                ui_data["lname"]
            ]

            if self.userObj["username"] != ui_data["uname"]:
                sql += '    ,username = %s\n'
                params.append(ui_data["uname"])

            if ui_data["pwd"]:
                sql += "    ,password = %s\n"
                params.append(bcrypt.hash(ui_data["pwd"]))

            sql += '    ,positionid = %s\n'

            params.append(ui_data["pos"])

            if self.binaryImage:
                sql += '    ,profile_pic = %s\n'
                params.append(psycopg2.Binary(self.binaryImage))

            sql += '    ,contact_person = %s\n'
            sql += '    ,contact_number = %s\n'
            sql += "    ,street_address = %s\n"
            sql += "    ,barangay = %s\n"
            sql += "    ,city_mun = %s\n"
            sql += "    ,province = %s\n"
            sql += "    ,region = %s\n"
            sql += "    ,psgc_id = %s\n"

            params.extend([
                ui_data["contact_person"],
                ui_data["contact_number"],
                addr['street'],
                addr['barangay'],
                addr['city_municipality'],
                addr['province'],
                addr['region'],
                addr['psgc_id'],
            ])

            sql += "WHERE\n"
            sql += "    school_id = %s\n"

            params.append(self.userObj['school_id'])

            self.db_tools.execute_query(sql, tuple(params))

            actionStr = f"Updated {ui_data['lname']}, {ui_data['fname']}'s information."
            sql  = "INSERT INTO cai.tbl_audit_trail(user_id, username, action)\n"
            sql += "VALUES (%s, %s, %s);\n"
            self.db_tools.execute_query(sql, (self.user["school_id"], self.user["username"], actionStr))

            self.accept()

        except Exception as e:
            CustomMessageBox.critical(self, "Database Error", f"Failed to register user: {str(e)}")

