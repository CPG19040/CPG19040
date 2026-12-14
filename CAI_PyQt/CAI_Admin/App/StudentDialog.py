import psycopg2, csv
from passlib.hash import bcrypt
from pathlib import Path

from PySide6.QtGui import QStandardItemModel, QStandardItem, QImage, QPixmap
from PySide6.QtWidgets import QApplication, QDialog, QFileDialog
from PySide6.QtCore import QCoreApplication, QSettings, Qt

from App.AddressHelper import PHAddressController
from App.FormAddNewStudent import Ui_AddNewStudentDialog
from App.FormEditStudent import Ui_EditStudentDialog

from App.Tools import CircularProgress, CustomMessageBox
from App.Style import Light_Theme, Dark_Theme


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


class Student:

    def __init__(self):
        self.db_tools = QApplication.instance().db_tools
        self.util     = QApplication.instance().utility
        self.circular_bar = CircularProgress()

    def count(self):
        sql = "SELECT COUNT(*) FROM cai.tbl_student_info;"
        record = self.db_tools.fetch_all(sql)

        count = 0

        if record:
            count = record[0]['count']

        return count

    def getStudentSchoolYear(self, studentid):
        sql = """
            SELECT school_year
            FROM cai.tbl_student_info
            WHERE studentid = %s
        """
        record = self.db_tools.fetch_all(sql, (studentid,))
        sy1 = sy2 = None

        if record:
            school_year = record[0]['school_year']

            if school_year:
                sy_list = school_year.split('-')
                sy1 = int(sy_list[0])
                sy2 = int(sy_list[1])

        return sy1, sy2

    def get_student_picture(self, studentid, isCircular=False, size=80):
        sql = """
            SELECT profile_pic
            FROM cai.tbl_student_info
            WHERE studentid = %s
        """
        record = self.db_tools.fetch_all(sql, (studentid,))
        pixmap = QPixmap(u":/Images/Images/profile.png")

        if record:
            img_data = record[0]['profile_pic']

            if img_data:
                image = QImage.fromData(bytes(img_data))

                if not image.isNull():
                    pixmap = QPixmap.fromImage(image)
                    
        pixmap = pixmap.scaled(
            size, size,
            Qt.AspectRatioMode.KeepAspectRatioByExpanding,
            Qt.TransformationMode.SmoothTransformation
        )

        if isCircular:
            pixmap = self.util.makeCircularPixmap(pixmap, size)

        return pixmap

    def search_student(self, school_year, text=""):
        sql  = 'SELECT\n'
        sql += '    stud.studentid\n'
        sql += '    ,stud.lastname\n'
        sql += '    ,stud.firstname\n'
        sql += '    ,stud.middlename\n'
        sql += '    ,sec.sectionname\n'
        sql += 'FROM\n'
        sql += '    cai.tbl_student_info stud\n'
        sql += 'INNER JOIN\n'
        sql += '    cai.tbl_section sec\n'
        sql += '    ON stud.sectionid = sec.sectionid\n'

        sql_params = []

        if text:
            sql += '    AND (\n'
            sql += '        stud.studentid ILIKE %s OR\n'
            sql += '        stud.lastname ILIKE %s OR\n'
            sql += '        stud.firstname ILIKE %s OR\n'
            sql += '        stud.middlename ILIKE %s OR\n'
            sql += '        sec.sectionname ILIKE %s\n'
            sql += '    )\n'

            search_term = f"%{text}%"
            sql_params.extend([search_term, search_term, search_term, search_term, search_term])

        sql += 'WHERE stud.school_year = %s\n'
        sql_params.append(school_year)

        sql += 'ORDER BY\n'
        sql += '    sec.sectionname, stud.lastname, stud.firstname ASC'

        sql_params = tuple(sql_params) if sql_params else None
        cursor, conn = self.db_tools.retrieve_records(sql, sql_params)

        if cursor:
            headers = ["STUDENT ID", "LAST NAME", "FIRST NAME", "MIDDLE NAME", "SECTION"]
            records = cursor.fetchall()
            model = QStandardItemModel(len(records), len(headers))
            model.setHorizontalHeaderLabels(headers)

            for row_idx, row_data in enumerate(records):

                for col_idx, value in enumerate(row_data):
                    item = QStandardItem(str(value) if value is not None else "")
                    item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)
                    model.setItem(row_idx, col_idx, item)

            cursor.close()
            conn.close()
            return model

        if conn: conn.close()
        return None

    def refresh_student_table(self, sectionid=None):
        sql  = 'SELECT\n'
        sql += '    stud.studentid AS "STUDENT ID"\n'
        sql += '    ,stud.lastname AS "LAST NAME"\n'
        sql += '    ,stud.firstname AS "FIRST NAME"\n'
        sql += '    ,stud.middlename AS "MIDDLE NAME"\n'
        sql += '    ,stud.gender AS "GENDER"\n'
        sql += 'FROM\n'
        sql += '    cai.tbl_student_info stud\n'
        sql += 'WHERE 1=1\n'

        sql_params = []

        if sectionid:
            sql += '    AND stud.sectionid = %s\n'
            sql_params.append(sectionid)

        sql += 'ORDER BY\n'
        sql += '    stud.lastname, stud.firstname ASC'

        sql_params = tuple(sql_params) if sql_params else None
        cursor, conn = self.db_tools.retrieve_records(sql, sql_params)

        if cursor:
            headers = [desc[0] for desc in cursor.description]
            records = cursor.fetchall()
            model = QStandardItemModel(len(records), len(headers))
            model.setHorizontalHeaderLabels(headers)

            for row_idx, row_data in enumerate(records):

                for col_idx, value in enumerate(row_data):
                    item = QStandardItem(str(value) if value is not None else "")
                    item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)
                    model.setItem(row_idx, col_idx, item)

            cursor.close()
            conn.close()
            return model

        if conn: conn.close()
        return None

    def refresh_student_cards(self, params, user:dict={}):
        schoolYear, sectionid, text = params

        sql = """
                SELECT
                stud.studentid
                ,stud.firstname
                ,stud.middlename
                ,stud.lastname
                ,stud.sectionid
                ,sec.sectionname
                ,stud.gender
                ,stud.password
                ,stud.profile_pic
            FROM cai.tbl_student_info stud
            LEFT JOIN
                cai.tbl_section sec
                ON stud.sectionid = sec.sectionid
            WHERE school_year = %s
        """

        params2 = [schoolYear]

        if user.get('position_name', '').upper() == "TEACHER":
            sql += """
                AND sec.teacherid = (
                    SELECT school_id
                    FROM cai.tbl_staff_info
                    WHERE school_id = %s
                )
            """
            params2.append(user["school_id"])

        if sectionid:
            sql += '    AND stud.sectionid = %s\n'
            params2.append(sectionid)

        # Global search across multiple columns
        if text:
            sql += """
                AND (
                    stud.studentid ILIKE %s OR
                    stud.firstname ILIKE %s OR
                    stud.lastname ILIKE %s
                )
            """

            # Append the search term 3 times to match the 3 placeholders
            search_term = f"%{text}%"
            params2.extend([search_term, search_term, search_term])

        sql += 'ORDER BY lastname ASC'

        cursor, conn = self.db_tools.retrieve_records(sql, tuple(params2))
        if cursor:
            records = cursor.fetchall()
            cursor.close()
            conn.close()
            return records

        if conn: conn.close()
        return list()

    def getStudentMastery(self):
        """
            This calculates the percentage for every quiz and adds a "Status" label based on their performance.
        """
        query = """
            SELECT
                studentid,
                lessonid,
                quizscore,
                totalitems,
                ROUND((quizscore::numeric / totalitems) * 100, 2) AS percentage,
                CASE
                    WHEN (quizscore::numeric / totalitems) >= 0.85 THEN 'Mastered'
                    WHEN (quizscore::numeric / totalitems) >= 0.70 THEN 'Developing'
                    ELSE 'Needs Review'
                END AS status,
                datetaken::DATE AS date_only
            FROM cai.tbl_quizscores
            WHERE studentid = %s
            ORDER BY datetaken DESC;
        """

    def getProgressOvertime(self):
        """
            To show if a student is improving across a specific grading period, you can group their average
            scores by date. This data is ideal for a line graph.
        """
        sql  = "SELECT\n"
        sql += "    datetaken::DATE as day,\n"
        sql += "    AVG((quizscore::numeric / totalitems) * 100) as daily_avg\n"
        sql += "FROM cai.tbl_quizscores\n"
        sql += "WHERE studentid = %s AND gradingperiod = %s\n"
        sql += "GROUP BY datetaken::DATE\n"
        sql += "ORDER BY day ASC;\n"

    def get_top3rd_ranking(self, gradingperiod):
        # RANK() creates competition ranking (e.g., 1, 1, 3)
        # DENSE_RANK() creates dense ranking (e.g., 1, 1, 2)

        query = """
            WITH QuizTotals AS (
                SELECT
                    Q.QUIZNUMBER,
                    Q.LESSONID,
                    (COUNT(CASE WHEN Q.DIFFICULTYLEVEL = 1 THEN 1 END) * M.EASY_MULTIPLIER) +
                    (COUNT(CASE WHEN Q.DIFFICULTYLEVEL = 2 THEN 1 END) * M.AVERAGE_MULTIPLIER) +
                    (COUNT(CASE WHEN Q.DIFFICULTYLEVEL = 3 THEN 1 END) * M.HARD_MULTIPLIER) AS max_score
                FROM (
                    SELECT QUIZNUMBER, LESSONID, GRADINGPERIOD, DIFFICULTYLEVEL FROM CAI.TBL_QUIZIDENTIFICATION
                    UNION ALL
                    SELECT QUIZNUMBER, LESSONID, GRADINGPERIOD, DIFFICULTYLEVEL FROM CAI.TBL_QUIZMULTIPLECHOICE
                    UNION ALL
                    SELECT QUIZNUMBER, LESSONID, GRADINGPERIOD, DIFFICULTYLEVEL FROM CAI.TBL_QUIZTRUEORFALSE
                ) Q
                JOIN CAI.TBL_SCOREMULTIPLIER M ON Q.QUIZNUMBER = M.QUIZNUMBER AND Q.LESSONID = M.LESSONID
                WHERE Q.GRADINGPERIOD = %s
                GROUP BY Q.QUIZNUMBER, Q.LESSONID, M.EASY_MULTIPLIER, M.AVERAGE_MULTIPLIER, M.HARD_MULTIPLIER
            ),
            StudentPercentages AS (
                SELECT
                    qs.studentid,
                    ((qs.quizscore::FLOAT / NULLIF(qt.max_score, 0)) * 100) AS quiz_percentage
                FROM cai.tbl_quizscores qs
                JOIN QuizTotals qt ON qs.quiznumber = qt.quiznumber AND qs.lessonid = qt.lessonid
                WHERE qs.gradingperiod = %s
                    AND qs.quizscore <= qt.max_score
            ),
            StudentAverages AS (
                SELECT
                    s.studentid,
                    s.firstname,
                    s.middlename,
                    s.lastname,
                    ROUND(AVG(sp.quiz_percentage)::numeric, 2) AS average_final_grade
                FROM StudentPercentages sp
                JOIN CAI.TBL_STUDENT_INFO s ON sp.studentid = s.studentid
                GROUP BY s.studentid, s.firstname, s.middlename, s.lastname
            ),
            RankedStudents AS (
                SELECT
                    studentid,
                    firstname,
                    middlename,
                    lastname,
                    average_final_grade,
                    DENSE_RANK() OVER (ORDER BY average_final_grade DESC) AS student_rank
                FROM StudentAverages
            )
            SELECT
                student_rank,
                studentid,
                firstname,
                middlename,
                lastname,
                average_final_grade
            FROM RankedStudents
            WHERE student_rank <= 3
                AND average_final_grade >= (
                                                SELECT passing_score
                                                FROM cai.tbl_grading_system
                                                WHERE category = 'Quiz'
                                            );
        """

        top3 = self.db_tools.fetch_all(query, (gradingperiod, gradingperiod))

        return top3

    def delete_student(self, ids, user):

        if isinstance(ids, list):
            ids = tuple(ids)
        elif not isinstance(ids, tuple):
            ids = (ids,)

        try:
            sql  = "WITH moved_rows AS (\n"
            sql += "    DELETE FROM CAI.TBL_STUDENT_INFO\n"
            sql += "    WHERE STUDENTID IN %s\n"
            sql += "    RETURNING *\n"
            sql += ")\n"
            sql += "INSERT INTO CAI.TBL_STUDENT_INFO_ARCHIVE (\n"
            sql += "    SCHOOL_YEAR, USERID, STUDENTID, LASTNAME, FIRSTNAME, MIDDLENAME, \n"
            sql += "    SECTIONID, PASSWORD, GENDER, PROFILE_PIC, \n"
            sql += "    CONTACT_PERSON, CONTACT_NUMBER, ARCHIVED_BY\n"
            sql += ")\n"
            sql += "SELECT \n"
            sql += "    SCHOOL_YEAR, USERID, STUDENTID, LASTNAME, FIRSTNAME, MIDDLENAME, \n"
            sql += "    SECTIONID, PASSWORD, GENDER, PROFILE_PIC, \n"
            sql += "    CONTACT_PERSON, CONTACT_NUMBER, %s \n"
            sql += "FROM moved_rows"

            self.db_tools.execute_query(sql, (ids, user["school_id"]))

            actionStr = f"Deleted students: {ids}"
            sql  = "INSERT INTO cai.tbl_audit_trail(user_id, username, action)\n"
            sql += "VALUES (%s, %s, %s);\n"
            self.db_tools.execute_query(sql, (user["school_id"], user["username"], actionStr))

            return True

        except Exception as e:
            print(f"Failed to delete students {ids}. Error: {str(e)}")
            return False


class AddNewStudentDialog(QDialog, Ui_AddNewStudentDialog):
    RESIZE_MARGIN = 8

    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.setWindowFlags(Qt.WindowType.FramelessWindowHint) # Remove OS default window frame
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.setMouseTracking(True)

        combo_boxes = [
            self.cmbSection,
            self.cmbGender,
            self.cmbSection_2,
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

        self.db_tools = QApplication.instance().db_tools
        self.util     = QApplication.instance().utility

        self.app_settings = QSettings("CAI_System", "CAI_Admin_AppSettings")
        self.is_dark_mode = self.app_settings.value("dark_mode", False, type=bool)

        if self.is_dark_mode:
            self.setStyleSheet(Dark_Theme.addNewStudent)
        else:
            self.setStyleSheet(Light_Theme.addNewStudent)

        self.displaySchoolYear()
        self.profile_pic = None
        self.binaryImage = None
        self.btnUploadPhoto.clicked.connect(self.update_photo)
        self.btnSave.clicked.connect(self.register)
        self.btnCancel.clicked.connect(self.reject)
        self.rb_importCSV.toggled.connect(lambda checked: self.update_state(not checked))
        self.btnBrowseCSV.clicked.connect(self.browse_csv)
        self.btnRefreshSY.clicked.connect(self.displaySchoolYear)
        self.progressBar.setVisible(False)
        self.txtContactNum.textChanged.connect(lambda: self.util.format_as_you_type(self.txtContactNum))

        sql = 'SELECT\n'
        sql += '    sectionid AS index\n'
        sql += '    ,sectionname AS itemname\n'
        sql += 'FROM cai.tbl_section\n'
        sql += 'ORDER BY sectionname ASC'

        self.util.populate_pulldown(self.cmbSection, sql, add_empty=True)
        self.util.populate_pulldown(self.cmbSection_2, sql, add_empty=True)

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

    def displaySchoolYear(self):
        _, base_year, next_year = self.util.get_dynamic_school_year_dates()
        self.spinBox_SY1.setValue(base_year)
        self.spinBox_SY2.setValue(next_year)

    def update_state(self, checked):
        self.widget_stud_info.setEnabled(checked)
        self.widget_form_emergency.setEnabled(checked)
        self.widget_CSV.setEnabled(not checked)

    def browse_csv(self):
        file_dialog = QFileDialog(self)
        file_dialog.setNameFilter("CSV files (*.csv)")

        if file_dialog.exec():
            selected_files = file_dialog.selectedFiles()

            if selected_files:
                self.txtCSVPath.setText(selected_files[0])

    def update_photo(self):
        self.profile_pic, self.binaryImage = self.util.browsePhoto(self, self.label_profile_pic.width(), self.label_profile_pic.height())

        if self.profile_pic:
            w = self.label_profile_pic.width()
            self.label_profile_pic.setPixmap(self.util.makeCircularPixmap(self.profile_pic, w))

    def register(self):

        if self.rb_importCSV.isChecked():
            self.import_from_csv(self.txtCSVPath.text())
            return

        sy1            = self.spinBox_SY1.value()
        sy2            = self.spinBox_SY2.value()
        firstname      = self.txtFirstName.text().strip()
        middlename     = self.txtMiddleName.text().strip()
        lastname       = self.txtLastName.text().strip()
        section        = self.cmbSection.currentData()
        password       = self.txtPassword.text()
        gender         = self.cmbGender.currentText()
        contact_person = self.txtContactPerson.text().strip()
        contact_number = self.txtContactNum.text().strip()

        errors = []

        if not sy1 or not sy2:
            errors.append("❌ School year cannot be empty.")
        if not firstname:
            errors.append("❌ First name cannot be empty.")
        if not lastname:
            errors.append("❌ Last name cannot be empty.")
        if not section:
            errors.append("❌ Please select a section.")
        if len(password) < 6:
            errors.append("❌ Password must be at least 6 characters long.")
        if not gender:
            errors.append("❌ Please select a gender.")

        if errors:
            CustomMessageBox.warning(self, "Validation Failed", "\n".join(errors))
            return

        addr = self.address_ctrl.get_address_data()

        sql = 'INSERT INTO cai.tbl_student_info(\n'
        sql += '    school_year\n'
        sql += "    ,studentid\n"
        sql += '    ,firstname\n'
        sql += '    ,middlename\n'
        sql += '    ,lastname\n'
        sql += '    ,sectionid\n'
        sql += '    ,password\n'
        sql += '    ,gender\n'
        sql += '    ,profile_pic\n'
        sql += '    ,contact_person\n'
        sql += '    ,contact_number\n'
        sql += "    ,street_address\n"
        sql += "    ,barangay\n"
        sql += "    ,city_mun\n"
        sql += "    ,province\n"
        sql += "    ,region\n"
        sql += "    ,psgc_id\n"
        sql += ')\n'
        sql += "VALUES (%s, \n"
        sql += "    to_char(CURRENT_DATE, 'YYYY') || '-' || lpad(nextval('cai.student_id_seq')::text, 4, '0') || '-STU', \n"
        sql += "    %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s);"

        self.db_tools.execute_query(sql, (
            f"{sy1}-{sy2}",
            firstname,
            middlename,
            lastname,
            section,
            bcrypt.hash(password),
            gender,
            psycopg2.Binary(self.binaryImage) if self.binaryImage else None,
            contact_person,
            contact_number,
            addr['street'],
            addr['barangay'],
            addr['city_municipality'],
            addr['province'],
            addr['region'],
            addr['psgc_id']
            )
        )
        CustomMessageBox.success(self, "Success", "Student registered successfully!")
        self.accept()

    def import_from_csv(self, csv_path):
        section = self.cmbSection_2.currentData()

        if not section:
            CustomMessageBox.warning(self, "Validation Failed", "Please select a section.")
            return 1

        if not csv_path:
            CustomMessageBox.warning(self, "Validation Failed", "Please select a CSV file.")
            return 1

        csv_file = Path(csv_path)
        if not csv_file.exists():
            CustomMessageBox.warning(self, "Validation Failed", f"{csv_path}\n\nThe path does not exist.")
            return 1

        sy1 = self.spinBox_SY1.value()
        sy2 = self.spinBox_SY2.value()

        if not sy1 or not sy2:
            CustomMessageBox.warning(self, "Validation Failed", "School year cannot be empty.")
            return 1

        required_columns = {'LAST NAME', 'FIRST NAME', 'PASSWORD', 'GENDER', 'CONTACT PERSON', 'CONTACT NUMBER'}
        rows_to_insert = []
        errors = []

        try:
            with open(csv_file, mode='r', encoding='utf-8-sig') as f:
                reader = csv.DictReader(f)

                if not reader.fieldnames:
                    CustomMessageBox.warning(self, "Validation Failed", "The CSV file is empty.")
                    return 1

                headers = {col.strip() for col in reader.fieldnames if col}
                missing_cols = required_columns - headers

                if missing_cols:
                    CustomMessageBox.warning(
                        self,
                        "Validation Failed",
                        f"Missing required columns in CSV:\n{', '.join(missing_cols)}"
                    )
                    return 1

                # Read all rows into memory to establish accurate row count
                all_rows = list(reader)
                total_rows = len(all_rows)

                if total_rows == 0:
                    CustomMessageBox.critical(self, "Empty Data", "The CSV file contains no data rows.")
                    return 1

                self.progressBar.setMaximum(total_rows)
                self.progressBar.setValue(0)
                self.progressBar.setVisible(True)

                skip_all = False
                no_all = False
                skipped_students = []

                for i, row in enumerate(all_rows, start=1):
                    row_idx = i + 1  # 1-based CSV line number (accounting for header)

                    # Process UI events so the progress bar refreshes
                    self.progressBar.setValue(i)
                    QCoreApplication.processEvents()

                    clean_row = {k.strip(): v.strip() for k, v in row.items() if k}

                    last_name  = clean_row.get('LAST NAME')
                    first_name = clean_row.get('FIRST NAME')
                    password   = clean_row.get('PASSWORD')
                    gender_raw = clean_row.get('GENDER')

                    name = self.util.formatFullname(first_name, clean_row.get('MIDDLE NAME', ''), last_name, order=1)

                    if not no_all and self.check_duplicate_student(last_name, first_name, clean_row.get('MIDDLE NAME', '')):

                        if not skip_all:
                            dlg_res = CustomMessageBox.question(
                                self,
                                "Duplicate Entry",
                                f"Student {name} already exists. Do you want to skip it?",
                                include_all=True
                            )

                            if dlg_res == CustomMessageBox.Yes:
                                skipped_students.append(name)
                                continue

                            elif dlg_res == CustomMessageBox.YesToAll:
                                skip_all = True
                                skipped_students.append(name)
                                continue

                            elif dlg_res == CustomMessageBox.NoToAll:
                                no_all = True

                        elif skip_all:
                            skipped_students.append(name)
                            continue

                    row_errors = []

                    if not last_name:
                        row_errors.append("Last Name is required")
                    if not first_name:
                        row_errors.append("First Name is required")
                    if not password:
                        row_errors.append("Password is required")

                    gender = self.util.validate_gender(gender_raw) if gender_raw else None
                    if not gender:
                        row_errors.append(f"Invalid Gender value '{gender_raw}'")

                    if row_errors:
                        errors.append(f"Row {row_idx}: {', '.join(row_errors)}")
                    else:
                        rows_to_insert.append((
                            f"{sy1}-{sy2}",
                            last_name,
                            first_name,
                            clean_row.get('MIDDLE NAME', ''),
                            section,
                            bcrypt.hash(password),
                            gender,
                            clean_row.get('CONTACT PERSON', ''),
                            clean_row.get('CONTACT NUMBER', '')
                        ))

        except Exception as e:
            CustomMessageBox.critical(self, "Error", f"Failed to read CSV file:\n{str(e)}")
            return 1
        finally:
            self.progressBar.setVisible(False)

        if errors:
            error_msg = "\n".join(errors[:10])
            if len(errors) > 10:
                error_msg += f"\n...and {len(errors) - 10} more error(s)."

            CustomMessageBox.critical(self, "CSV Validation Errors", f"Please fix the following issues:\n\n{error_msg}")
            return 1

        if not rows_to_insert:
            CustomMessageBox.warning(self, "No Records", "No valid records available to insert.")
            return 1

        # Database Batch Insertion Phase
        total_insert_rows = len(rows_to_insert)
        self.progressBar.setVisible(True)
        self.progressBar.setMaximum(total_insert_rows)
        self.progressBar.setValue(0)

        sql = """
            INSERT INTO cai.tbl_student_info (
                school_year, studentid, lastname, firstname, middlename,
                sectionid, password, gender, contact_person, contact_number
            ) VALUES (
                %s,
                to_char(CURRENT_DATE, 'YYYY') || '-' || lpad(nextval('cai.student_id_seq')::text, 4, '0') || '-STU',
                %s, %s, %s, %s, %s, %s, %s, %s
            );
        """

        try:
            # Batch insert using executemany or an atomic loop with transaction safety
            for i, params in enumerate(rows_to_insert, start=1):
                self.db_tools.execute_query(sql, params)
                self.progressBar.setValue(i)
                QCoreApplication.processEvents()

        except Exception as e:
            CustomMessageBox.critical(self, "Database Error", f"Failed during insertion:\n{str(e)}")
            return 1
        finally:
            self.progressBar.setVisible(False)

        CustomMessageBox.success(self, "Success", f"Successfully imported {len(rows_to_insert)} student record(s).")
        return 0

    def check_duplicate_student(self, last_name, first_name, middle_name):
        existing_student = self.db_tools.fetch_all(
            """
                SELECT studentid FROM cai.tbl_student_info
                WHERE UPPER(lastname) = UPPER(%s)
                    AND UPPER(firstname) = UPPER(%s)
                    AND UPPER(middlename) = UPPER(%s)
            """,
            (last_name, first_name, middle_name)
        )

        if existing_student:
            return True

        return False

    def refresh_student_info(self, student_id):
        sql = 'SELECT\n'
        sql += '    stud.studentid\n'
        sql += '    ,stud.lastname\n'
        sql += '    ,stud.firstname \n'
        sql += '    ,stud.middlename\n'
        sql += '    ,sec.sectionname\n'
        sql += '    ,stud.gender\n'
        sql += '    ,stud.password\n'
        sql += '    ,stud.profile_pic\n'
        sql += '    ,stud.contact_person\n'
        sql += '    ,stud.contact_number\n'
        sql += "    ,street_address\n"
        sql += "    ,barangay\n"
        sql += "    ,city_mun\n"
        sql += "    ,province\n"
        sql += "    ,region\n"
        sql += "    ,psgc_id\n"
        sql += 'FROM\n'
        sql += '    cai.tbl_student_info stud\n'
        sql += 'LEFT JOIN\n'
        sql += '    cai.tbl_section sec\n'
        sql += '    ON stud.sectionid = sec.sectionid\n'
        sql += 'WHERE\n'
        sql += '    stud.studentid = %s\n'

        cursor, conn = self.db_tools.retrieve_records(sql, (student_id,))

        if cursor:
            record = cursor.fetchone()
            cursor.close()
            conn.close()
            return record

        return tuple([""] * 10)  # Return a tuple with 10 empty string values if no record is found

    def update_section_stats(self, student_id):
        if not student_id:
            return tuple([0, 0, 0])

        sql = "SELECT\n"
        sql += "    COUNT(*),\n"
        sql += "    COUNT(*) FILTER (WHERE UPPER(gender) = 'MALE'),\n"
        sql += "    COUNT(*) FILTER (WHERE UPPER(gender) = 'FEMALE')\n"
        sql += "FROM\n"
        sql += "    cai.tbl_student_info\n"
        sql += "WHERE sectionid = (\n"
        sql += "    SELECT sectionid FROM cai.tbl_student_info WHERE studentid = %s\n"
        sql += ")"

        cur, conn = self.db_tools.retrieve_records(sql, (student_id,))
        if cur:
            record = cur.fetchone()
            conn.close()
            return record

        conn.close()
        return tuple([0, 0, 0])




class StudentEditorDialog(QDialog, Ui_EditStudentDialog):
    RESIZE_MARGIN = 8

    def __init__(self, user, studentid=None):
        super().__init__()
        self.setupUi(self)

        self.setWindowFlags(Qt.WindowType.FramelessWindowHint) # Remove OS default window frame
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.setMouseTracking(True)

        combo_boxes = [
            self.cmbSection,
            self.cmbGender,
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

        self.db_tools = QApplication.instance().db_tools
        self.util     = QApplication.instance().utility

        if self.util.isEmpty(studentid) or self.util.isEmpty(user):
            self.reject()

        self.app_settings = QSettings("CAI_System", "CAI_Admin_AppSettings")
        self.is_dark_mode = self.app_settings.value("dark_mode", False, type=bool)

        if self.is_dark_mode:
            self.setStyleSheet(Dark_Theme.editStudent)
        else:
            self.setStyleSheet(Light_Theme.editStudent)

        self.image_data = None
        self.user = user

        self.txtContactNum.clear()
        self.displaySchoolYear(studentid)

        self.btnUpdate.clicked.connect(lambda: self.edit(studentid))
        self.btnCancel.clicked.connect(self.reject)
        self.btnUploadPhoto.clicked.connect(self.update_photo)
        self.btnRefreshSY.clicked.connect(lambda: self.displaySchoolYear(studentid))
        self.txtContactNum.textChanged.connect(lambda: self.util.format_as_you_type(self.txtContactNum))

        sql = 'SELECT\n'
        sql += '    sectionid AS index\n'
        sql += '    ,sectionname AS itemname\n'
        sql += 'FROM cai.tbl_section\n'
        sql += 'ORDER BY sectionname ASC'

        self.util.populate_pulldown(self.cmbSection, sql, add_empty=True)
        sy = lname = fname = mname = sectionid = gender = contact_person = contact_num = ""
        record = self.get_student_info(studentid)

        if record:
            (
                sy, _, lname, fname, mname, sectionid, gender, _, self.image_data, contact_person,
                contact_num, street_address, barangay, city_mun, province, region, _
            ) = record

            # --- Add Profile Picture Logic Here ---
            if self.image_data:
                image = QImage.fromData(bytes(self.image_data))
                if not image.isNull():
                    pixmap = QPixmap.fromImage(image)
                    w = self.label_profile_pic.width()
                    self.label_profile_pic.setPixmap(self.util.makeCircularPixmap(pixmap, w))
                else:
                    self.label_profile_pic.setText("Invalid Image")

        self.txtFirstName.setText(f"{fname}")
        self.txtMiddleName.setText(f"{mname}")
        self.txtLastName.setText(f"{lname}")

        sec_index = self.cmbSection.findData(sectionid)
        if sec_index != -1:
            self.cmbSection.setCurrentIndex(sec_index)

        gen_index = self.cmbGender.findText(gender)
        if gen_index != -1:
            self.cmbGender.setCurrentIndex(gen_index)

        self.txtContactPerson.setText(f"{contact_person}")
        self.txtContactNum.setText(f"{contact_num}")

        self.address_ctrl = PHAddressController(
            cmb_region=self.comboBox_Region,
            cmb_province=self.comboBox_Province,
            cmb_city_mun=self.comboBox_City,
            cmb_barangay=self.comboBox_Barangay,
            txt_street=self.txtStreet,
            parent=self,
        )

        self.address_ctrl.set_address(region, province, city_mun, barangay, street_address)
        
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

    def displaySchoolYear(self, studentid):
        base_year, next_year = Student().getStudentSchoolYear(studentid)

        if not base_year and not next_year:
            _, base_year, next_year = self.util.get_dynamic_school_year_dates()

        if base_year and next_year:
            self.spinBox_SY1.setValue(base_year)
            self.spinBox_SY2.setValue(next_year)

    def get_student_info(self, studentid):
        sql  = 'SELECT\n'
        sql += '    stud.school_year\n'
        sql += '    ,stud.studentid\n'
        sql += '    ,stud.lastname\n'
        sql += '    ,stud.firstname \n'
        sql += '    ,stud.middlename\n'
        sql += '    ,sec.sectionid\n'
        sql += '    ,stud.gender\n'
        sql += '    ,stud.password\n'
        sql += '    ,stud.profile_pic\n'
        sql += '    ,stud.contact_person\n'
        sql += '    ,stud.contact_number\n'
        sql += "    ,street_address\n"
        sql += "    ,barangay\n"
        sql += "    ,city_mun\n"
        sql += "    ,province\n"
        sql += "    ,region\n"
        sql += "    ,psgc_id\n"
        sql += 'FROM\n'
        sql += '    cai.tbl_student_info stud\n'
        sql += 'LEFT JOIN\n'
        sql += '    cai.tbl_section sec\n'
        sql += '    ON stud.sectionid = sec.sectionid\n'
        sql += 'WHERE\n'
        sql += '    stud.studentid = %s\n'

        cursor, conn = self.db_tools.retrieve_records(sql, (studentid,))

        if cursor:
            record = cursor.fetchone()
            cursor.close()
            conn.close()
            return record

        conn.close()
        return tuple([""] * 10) # Return a tuple with 10 empty string values if no record is found

    def edit(self, studentid):

        try:
            sy1            = self.spinBox_SY1.value()
            sy2            = self.spinBox_SY2.value()
            firstname      = self.txtFirstName.text().strip()
            middlename     = self.txtMiddleName.text().strip()
            lastname       = self.txtLastName.text().strip()
            section        = self.cmbSection.currentData()
            password       = self.txtPassword.text()
            gender         = self.cmbGender.currentText()
            contact_person = self.txtContactPerson.text().strip()
            contact_number = self.txtContactNum.text().strip()

            errors = []

            if not sy1 or not sy2:
                errors.append("❌ School year cannot be empty.")
            if not firstname:
                errors.append("❌ First name cannot be empty.")
            if not lastname:
                errors.append("❌ Last name cannot be empty.")
            if not section:
                errors.append("❌ Please select a section.")
            if password and len(password) < 6:
                errors.append("❌ Password must be at least 6 characters long.")
            if not gender:
                errors.append("❌ Please select a gender.")

            if errors:
                CustomMessageBox.warning(self, "Validation Failed", "\n".join(errors))
                return

            addr = self.address_ctrl.get_address_data()

            sql  = "UPDATE cai.tbl_student_info\n"
            sql += "SET\n"
            sql += "    school_year = %s\n"
            sql += "    ,firstname = %s\n"
            sql += "    ,middlename = %s\n"
            sql += "    ,lastname = %s\n"
            sql += "    ,sectionid = %s\n"

            params = [
                f"{sy1}-{sy2}",
                firstname,
                middlename,
                lastname,
                section
            ]

            if password:
                sql += "    ,password = %s\n"
                params.append(bcrypt.hash(password))

            sql += "    ,gender = %s\n"
            sql += "    ,contact_person = %s\n"
            sql += "    ,contact_number = %s\n"
            sql += "    ,street_address = %s\n"
            sql += "    ,barangay = %s\n"
            sql += "    ,city_mun = %s\n"
            sql += "    ,province = %s\n"
            sql += "    ,region = %s\n"
            sql += "    ,psgc_id = %s\n"
            sql += "    ,profile_pic = %s\n"
            sql += "WHERE\n"
            sql += "    studentid = %s\n"

            params.extend([
                gender,
                contact_person,
                contact_number,
                addr['street'],
                addr['barangay'],
                addr['city_municipality'],
                addr['province'],
                addr['region'],
                addr['psgc_id'],
                self.image_data,
                studentid
            ])

            self.db_tools.execute_query(sql, tuple(params))

            # Log
            actionStr = f"Edited: {studentid}"
            sql  = "INSERT INTO cai.tbl_audit_trail(user_id, username, action)\n"
            sql += "VALUES (%s, %s, %s);\n"
            self.db_tools.execute_query(sql, (self.user["school_id"], self.user["username"], actionStr))

            self.accept()

        except Exception as e:
            print(f"Error: {e}")
            return

    def update_photo(self):
        pixmap, binaryImage = self.util.browsePhoto(self, self.label_profile_pic.width(), self.label_profile_pic.height())

        if pixmap:
            w = self.label_profile_pic.width()
            self.label_profile_pic.setPixmap(self.util.makeCircularPixmap(pixmap, w))

        if binaryImage:
            self.image_data = binaryImage


