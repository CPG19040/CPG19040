from functools import partial
import os, csv, base64

# PyQt Imports
from PySide6.QtCore import QBuffer, QEvent, QIODevice, QSettings, QTimer, QDateTime, QPoint, QEasingCurve, QPropertyAnimation, QParallelAnimationGroup, Qt, QDate
from PySide6.QtWidgets import QHBoxLayout, QMainWindow, QHeaderView, QDialog, QFileDialog, QApplication, QButtonGroup, QLabel, QSizePolicy, QSpacerItem, QWidget
from PySide6.QtGui import QFontDatabase, QImage, QPixmap, QGuiApplication, QStandardItemModel, QStandardItem
from shiboken6 import isValid

# Core App Logic/Main Windows
from App.FormHome import Ui_Home
from App.Style import Light_Theme, Dark_Theme
from App.Login import Login
from App.Tools import CardStudent, CircularProgress, ClickFilter, Utility, CustomMessageBox, CrossPlatformPrinter, CardRanking
from App.CRUDTools import DatabaseTools
from App.Report import StudentListReporter, QuizReporter
from App.Logger import setup_logger

# Dialogs
from App.StudentDialog import Student, AddNewStudentDialog, StudentEditorDialog
from App.UserDialog import Staff, AddUserDialog, EditUserDialog
from App.SectionDialog import Section
from App.Lessons import Lesson, LessonDialog
from App.Quiz import Quiz, CardQuiz


class Controller:

    GRADING_PERIOD = 0

    def __init__(self):
        self.user_settings = QSettings("CAI_System", "CAI_Admin_UserInfo")
        self.app_settings  = QSettings("CAI_System", "CAI_Admin_AppSettings")

        self.app          = QApplication.instance()
        self.app.db_tools = DatabaseTools()
        self.app.utility  = Utility()
        self.app.logger   = setup_logger("CAI_System", "admin_activity.log")

        self.user = {}

        # Dark Mode Theme Preference (Default: False)
        self.is_dark_mode = self.app_settings.value("dark_mode", False, type=bool)

        self.login_win = Login()
        self.login_win.txtUsername.returnPressed.connect(self.login_win.btnLogin.click)
        self.login_win.txtPassword.returnPressed.connect(self.login_win.btnLogin.click)
        self.login_win.login_success.connect(self.on_login_success)

        self.cards = [] # Keep a list of your card widgets
        self.last_selected_card = None

        self.load_fonts()
        self.check_session()

    def check_session(self):
        sid = self.user_settings.value("school_id")
        if sid:
            user = {
                "school_id": sid,
                "username": self.user_settings.value("username"),
                "firstname": self.user_settings.value("firstname"),
                "lastname": self.user_settings.value("lastname"),
                "position_id": self.user_settings.value("position_id"),
                "position_name": self.user_settings.value("position_name")
            }
            self.show_home(user)
        else:
            self.login_win.show()

    def on_login_success(self, user):
        for key, val in user.items():
            self.user_settings.setValue(key, val)

        self.user_settings.sync()
        self.show_home(user)

    def toggle_theme(self, value):
        """Toggles dark mode on/off and persists the preference."""
        if value == 1:
            self.is_dark_mode = True
            self.ui.label_darkmode.setText("ON")
            self.ui.btnDarkModeToggle.setStyleSheet("""
                QScrollBar:horizontal {
                    background: #555;
                    height: 24px;
                    border-radius: 12px;
                    margin: 0px;
                }

                QScrollBar::handle:horizontal {
                    background: #BB86FC;
                    min-width: 20px;
                    border-radius: 10px;
                    margin: 2px;
                }

                QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
                    width: 0px;
                    background: none;
                }
            """)
        else:
            self.is_dark_mode = False
            self.ui.label_darkmode.setText("OFF")
            self.ui.btnDarkModeToggle.setStyleSheet("""
                QScrollBar:horizontal {
                    background: #ccc;
                    height: 24px;
                    border-radius: 12px;
                    margin: 0px;
                }

                QScrollBar::handle:horizontal {
                    background: #ffffff;
                    min-width: 20px;
                    border-radius: 10px;
                    margin: 2px;
                }

                QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
                    width: 0px;
                    background: none;
                }
            """)

        self.app_settings.setValue("dark_mode", self.is_dark_mode)
        self.app_settings.sync()
        self.apply_theme()

    def apply_theme(self):

        if self.is_dark_mode:
            self.home_win.setStyleSheet(Dark_Theme.home_win)
            self.ui.centralwidget.setStyleSheet(Dark_Theme.centralWidget)
            self.ui.frame_header.setStyleSheet(Dark_Theme.frame_header)
            self.ui.widget_header_welcome.setStyleSheet(Dark_Theme.widget_header_welcome)
            self.ui.frame_ranking_title.setStyleSheet(Dark_Theme.frame_ranking_title)
            self.ui.navigationBar.setStyleSheet(Dark_Theme.navigationBar)
            self.ui.widget_body.setStyleSheet(Dark_Theme.widget_body)
            self.ui.widget_datetime.setStyleSheet(Dark_Theme.widget_datetime)
            self.ui.widget_toggle_gp.setStyleSheet(Dark_Theme.widget_toggle_gp)
            self.ui.widget_difficulty_toggle.setStyleSheet(Dark_Theme.widget_difficulty_toggle)
            self.ui.widget_remarks.setStyleSheet(Dark_Theme.widget_remarks)
            self.ui.widget_quizselector.setStyleSheet(Dark_Theme.widget_quizselector)

        else: # Light mode
            self.home_win.setStyleSheet(Light_Theme.home_win)
            self.ui.centralwidget.setStyleSheet(Light_Theme.centralWidget)
            self.ui.frame_header.setStyleSheet(Light_Theme.frame_header)
            self.ui.widget_header_welcome.setStyleSheet(Light_Theme.widget_header_welcome)
            self.ui.frame_ranking_title.setStyleSheet(Light_Theme.frame_ranking_title)
            self.ui.navigationBar.setStyleSheet(Light_Theme.navigationBar)
            self.ui.widget_body.setStyleSheet(Light_Theme.widget_body)
            self.ui.widget_datetime.setStyleSheet(Light_Theme.widget_datetime)
            self.ui.widget_toggle_gp.setStyleSheet(Light_Theme.widget_toggle_gp)
            self.ui.widget_difficulty_toggle.setStyleSheet(Light_Theme.widget_difficulty_toggle)
            self.ui.widget_remarks.setStyleSheet(Light_Theme.widget_remarks)
            self.ui.widget_quizselector.setStyleSheet(Light_Theme.widget_quizselector)

    def show_home(self, user:dict):
        self.app.logger.info("Initializing Admin Dashboard window...")
        self.user = user

        # Safely tear down existing window if it already exists
        if hasattr(self, "home_win") and self.home_win is not None:

            if isValid(self.home_win):

                # Stop active timers or loops to avoid firing signals into destroyed objects
                if hasattr(self, "timer") and self.timer.isActive():
                    self.timer.stop()

                # Disconnect signals if necessary and schedule C++ deletion
                self.home_win.hide()
                self.home_win.setParent(None)
                self.home_win.deleteLater()

            self.home_win = None

        self.home_win = HomeWindow()
        self.ui = Ui_Home()
        self.ui.setupUi(self.home_win)
        self.home_win.header_widget = self.ui.frame_header

        # Apply stored theme preference
        self.ui.btnDarkModeToggle.setValue(1 if self.is_dark_mode else 0)
        self.toggle_theme(self.is_dark_mode)
        self.apply_theme()

        # self.home_win.showMaximized()
        self.ui.btnMinimize.clicked.connect(self.home_win.showMinimized)
        self.ui.btnMaximize.clicked.connect(lambda: self.home_win.showMaximized() if not self.home_win.isMaximized() else self.home_win.showNormal())
        self.ui.btnClose.clicked.connect(self.home_win.close)

        # Timer for Clock
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_clock)
        self.timer.start(1000)

        self.ui.btnUserName.setText(f"{user['firstname']} {user['lastname']}")
        self.ui.labelPosition.setText(user['position_name'])

        self.ui.HBoxLayout_Ranking.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.home_win.search_widgets = [
            self.ui.txt_classList_search,
            self.ui.txtSearchLesson,
            self.ui.txt_search_user,
            self.ui.txt_search_score_idv
        ]

        for widget in self.home_win.search_widgets:
            parentWidget = widget.parentWidget()
            parentWidget.setProperty("_hover", False)
            parentWidget.setProperty("_focus", False)
            parentWidget.style().unpolish(parentWidget)
            parentWidget.style().polish(parentWidget)
            widget.setMouseTracking(True)
            widget.setAttribute(Qt.WidgetAttribute.WA_Hover, True)

            widget.installEventFilter(self.home_win)

        self.card_layout = self.ui.gridLayout_stud_card
        self.card_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.card_layout.setSpacing(10)

        self.gradingperiod_group = QButtonGroup(self.home_win)
        self.gradingperiod_group.setExclusive(True)
        gp_map = { 1: self.ui.btn_manual, 2: self.ui.btn_auto }

        for idx, btn in gp_map.items():
            btn.setCheckable(True)
            self.gradingperiod_group.addButton(btn, idx)
            btn.clicked.connect(lambda checked, i=idx: self.handle_gp_click(i))

        self.ui.btn_manual.setChecked(True)
        self.get_dynamic_grading_period_dates()
        self.displayDashboard()

        self.ui.txt_classList_search.textChanged.connect(self.display_student_cards)
        self.ui.cmb_school_year.currentIndexChanged.connect(lambda: self.handle_student_searching())

        self.nav_group = QButtonGroup(self.home_win)
        self.nav_group.setExclusive(True)

        # Navigation
        self.nav_map = {
            self.ui.btnHome: 0,
            self.ui.btnStudentList: 1,
            self.ui.btnLesson: 2,
            self.ui.btnQuiz: 3,
            self.ui.btnSections: 4,
            self.ui.btnReports: 5,
            self.ui.btnUsers: 6,
            self.ui.btnUtility: 7,
        }

        for btn, idx in self.nav_map.items():
            btn.setCheckable(True)
            self.nav_group.addButton(btn)
            btn.clicked.connect(lambda checked, i=idx: self.handle_nav_click(i))

        self.ui.btnHome.setChecked(True)

        pic = Staff().get_user_profile_pic(user["school_id"])

        if pic:
            self.ui.btnUserName.setIcon(pic)

        self.app.focusChanged.connect(self.on_txtsearch_focus)
            
        dashboard_widgets = [
            (1, self.ui.btnStudentList, self.ui.widget_student),
            (2, self.ui.btnLesson, self.ui.widget_lessons),
            (6, self.ui.btnUsers, self.ui.widget_teachers)
        ]

        def click_widget(btn, idx):
            btn.setChecked(True)
            self.handle_nav_click(idx)
            if idx == 6:
                self.ui.txt_search_user.setText("teacher")

        for widgets in dashboard_widgets:
            idx, btn, widget = widgets
            click_filter = ClickFilter(widget)
            widget.installEventFilter(click_filter)
            click_filter.clicked.connect(partial(click_widget, btn, idx))

        # Student List
        self.ui.btnRefreshSY.clicked.connect(self.get_dynamic_grading_period_dates)
        self.ui.btnAddStudent.clicked.connect(self.register_student)
        self.ui.btnDeleteStudent.clicked.connect(lambda: self.delete_student(user))
        self.ui.btnEditStudent.clicked.connect(lambda: self.edit_student(user))
        self.ui.btnPrintStudentList.clicked.connect(self.print_student_list)
        self.ui.btnClearSearch_1.clicked.connect(lambda: self.ui.txt_classList_search.clear())

        # Lesson
        self.ui.btnLessonView.clicked.connect(self.view_lesson)
        self.ui.btnLessonAdd.clicked.connect(lambda: self.showLessonDialog(1))
        self.ui.btnLessonEdit.clicked.connect(lambda: self.showLessonDialog(2))
        self.ui.txtSearchLesson.textChanged.connect(lambda searchText: self.displayLessons(searchText))
        self.ui.btnRefreshLessonTable.clicked.connect(self.displayLessons)
        self.ui.btnClearSearch_2.clicked.connect(lambda: self.ui.txtSearchLesson.clear())

        # Quiz
        self.difficulty_group = QButtonGroup(self.home_win)
        self.difficulty_group.setExclusive(True)
        self.level_map = { 1: self.ui.btnEasy, 2: self.ui.btnAverage, 3: self.ui.btnHard }

        for idx, btn in self.level_map.items():
            btn.setCheckable(True)
            self.difficulty_group.addButton(btn, idx)
            btn.clicked.connect(lambda checked, i=idx: self.handle_level_click(i))

        self.ui.btnEasy.setChecked(True)

        self.ui.quiz_no.valueChanged.connect(self.display_quiz)
        self.ui.cbGradingPeriod.currentIndexChanged.connect(self.handle_quiz_filter)
        self.ui.cbLessonName.currentIndexChanged.connect(self.cbLesson_selection_change)
        self.ui.checkBoxPublish.clicked.connect(self.save_quiz_publishing)
        self.ui.checkBoxPublish.setVisible(False)
        self.ui.btnQuizAdd.clicked.connect(self.showQuizDialog)

        # Sections
        self.ui.comboBox_Section.currentIndexChanged.connect(self.display_section_info)
        self.sectionObj = Section(user)
        self.teacherid  = None
        add_empty       = True

        if user["position_name"].upper() in ["TEACHER", "SUBSTITUTE", "OTHERS"]:
            self.teacherid = user.get("school_id", None)
            add_empty = False

        self.sectionObj.populate_sections(self.ui.cmb_studSection, '', add_empty, teacherid=self.teacherid)
        self.sectionObj.populate_sections(self.ui.comboBox_Section, '', False, teacherid=self.teacherid)
        self.ui.cmb_studSection.currentIndexChanged.connect(self.handle_student_searching)
        self.ui.btnSectionAdd.clicked.connect(self.register_section)
        self.ui.btnSectionDelete.clicked.connect(self.delete_selected_sections)
        self.ui.btnSectionEdit.clicked.connect(self.section_edit)

        # Reports
        self.sectionObj.populate_sections(self.ui.comboBox_ReportsSection, '', False, teacherid=self.teacherid)
        self.ui.cmb_school_year_2.currentIndexChanged.connect(self.handle_report_stud_prog_filter)
        self.ui.comboBox_ReportsSection.currentIndexChanged.connect(self.handle_report_stud_prog_filter)
        self.ui.spin_quiz_no.valueChanged.connect(self.handle_report_stud_prog_filter)
        self.ui.comboBox_ReportsLesson.currentIndexChanged.connect(self.handle_report_stud_prog_filter)
        self.ui.comboBox_ReportsGradingPeriod.currentIndexChanged.connect(self.handle_grading_period_change)
        self.reports_selectedRow_idv = None
        self.initialize_table_quiz_score_idv()
        self.ui.cb_gp_quiz_idv.currentIndexChanged.connect(lambda: self.cb_gp_quiz_idv_selectionChanged())
        self.ui.cmb_school_year_3.currentIndexChanged.connect(lambda: self.handle_report_student_idv())
        self.ui.txt_search_score_idv.textChanged.connect(lambda: self.handle_report_student_idv())
        self.ui.btnClearSearch_4.clicked.connect(lambda: self.ui.txt_search_score_idv.clear())
        self.ui.btnPrintQuizScores.clicked.connect(self.generate_quizscores_report)

        # Users
        self.ui.btnAddNewUser.clicked.connect(lambda: self.add_user(user))
        self.ui.btnEditUserInfo.clicked.connect(lambda: self.update_user(user, 2))
        self.ui.btnUserName.clicked.connect(lambda: self.update_user(user))
        self.ui.btnLogout.clicked.connect(self.logout)
        self.ui.txt_search_user.textChanged.connect(lambda text: self.displayUsers(text))
        self.ui.btnClearSearch_5.clicked.connect(lambda: self.ui.txt_search_user.clear())
        self.ui.btnRefreshUsers.clicked.connect(lambda: self.displayUsers())
        self.ui.btnDeleteUser.clicked.connect(lambda: self.delete_user(user))

        # Utilities
        self.ui.btn_manual.setChecked(True)
        self.ui.btnSaveSettings_SY.clicked.connect(self.saveSchoolYear_gradingPeriod)
        self.ui.btnBrowseLessonsCSV.clicked.connect(self.browse_lessons_csv)
        self.ui.btnImportAllLessons.clicked.connect(self.import_lessons)
        self.ui.btnSaveSettings_quiz.clicked.connect(self.update_passing_score)
        self.ui.btnDarkModeToggle.valueChanged.connect(self.toggle_theme)

        if user["position_name"].upper() in ["TEACHER", "SUBSTITUTE", "OTHERS"]:
            self.ui.btnUsers.setVisible(False)
            self.ui.btnAddStudent.setVisible(False)
            self.ui.btnEditStudent.setVisible(False)
            self.ui.btnDeleteStudent.setVisible(False)
            self.ui.widget_SY_settings.setVisible(False)
            self.ui.widget_lesson_settings.setVisible(False)
            self.ui.widget_quiz_settings.setVisible(False)
            self.ui.btnSectionAdd.setVisible(False)
            self.ui.btnSectionEdit.setVisible(False)
            self.ui.btnSectionDelete.setVisible(False)
            self.ui.tabWidget_utility.setTabVisible(1, False)
            self.ui.tabWidget_utility.setTabVisible(2, False)

        self.login_win.close()
        self.home_win.show()

    def on_txtsearch_focus(self, old_widget, now_widget):
        if not hasattr(self, 'ui') or not hasattr(self, 'home_win') or self.home_win is None:
            return

        if now_widget in self.home_win.search_widgets:
            parentWidget = now_widget.parentWidget()

            if parentWidget:
                parentWidget.setProperty("_focus", True)
                parentWidget.style().unpolish(parentWidget)
                parentWidget.style().polish(parentWidget)

        elif old_widget in self.home_win.search_widgets:
            parentWidget = old_widget.parentWidget()

            if parentWidget:
                parentWidget.setProperty("_focus", False)
                parentWidget.style().unpolish(parentWidget)
                parentWidget.style().polish(parentWidget)

    def displayDashboard(self):
        self.ui.label_lessons_total.setText(f"{Lesson().count()}")
        self.ui.label_student_total.setText(f"{Student().count()}")
        self.ui.label_teachers_total.setText(f"{Staff().count()}")

        student = Student()
        top3 = student.get_top3rd_ranking(self.GRADING_PERIOD)

        self.horizontalSpacer1 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)
        self.horizontalSpacer2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        while self.ui.HBoxLayout_Ranking.count():
            item = self.ui.HBoxLayout_Ranking.takeAt(0)
            widget = item.widget()

            if widget:
                try: widget.clicked.disconnect()
                except: pass
                widget.setParent(None)
                widget.deleteLater()

        self.ui.HBoxLayout_Ranking.addItem(self.horizontalSpacer1)

        if not top3:
            label = QLabel("No ranking data available.")
            label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            self.ui.HBoxLayout_Ranking.addWidget(label)

        for row in top3:
            card_ranking = CardRanking()
            avatar_width = card_ranking.label_profile.width()
            profile_pic  = student.get_student_picture(row['studentid'], size=avatar_width)
            circular_pic = self.app.utility.makeCircularPixmap(profile_pic, avatar_width)
            middle_name  = row.get('middlename', '')
            full_name    = self.app.utility.formatFullname(row['firstname'], middle_name, row['lastname'])

            card_ranking.avatar = circular_pic
            card_ranking.name   = full_name
            card_ranking.score  = row['average_final_grade']
            card_ranking.student_rank = row['student_rank']
            card_ranking.set_ranking_info()
            self.ui.HBoxLayout_Ranking.addWidget(card_ranking)

        self.ui.HBoxLayout_Ranking.addItem(self.horizontalSpacer2)

    def handle_student_searching(self):
        self.display_student_info()
        searchStr = self.ui.txt_classList_search.text().strip()
        self.display_student_cards(searchStr)

    def slide_to_page(self, index):
        stack = self.ui.stackedWidget

        if stack.currentIndex() == index:
            return

        current_page = stack.currentWidget()
        next_page = stack.widget(index)
        width = stack.width()

        next_page.setGeometry(width, 0, width, stack.height())
        next_page.show()
        next_page.raise_()

        self.anim_group = QParallelAnimationGroup()

        # Slide next page IN (from right to center)
        anim_in = QPropertyAnimation(next_page, b"pos")
        anim_in.setDuration(450)
        anim_in.setStartValue(QPoint(width, 0))
        anim_in.setEndValue(QPoint(0, 0))
        anim_in.setEasingCurve(QEasingCurve.Type.OutCubic)

        # Slide current page OUT (from center to left)
        anim_out = QPropertyAnimation(current_page, b"pos")
        anim_out.setDuration(450)
        anim_out.setStartValue(QPoint(0, 0))
        anim_out.setEndValue(QPoint(-width, 0))
        anim_out.setEasingCurve(QEasingCurve.Type.OutCubic)

        self.anim_group.addAnimation(anim_in)
        self.anim_group.addAnimation(anim_out)

        # On finish, update the StackedWidget index to "reset" the layout
        self.anim_group.finished.connect(lambda: stack.setCurrentIndex(index))
        self.anim_group.start()

    def handle_nav_click(self, index):
        self.slide_to_page(index)

        if index == 0:
            self.displayDashboard()
            self.get_dynamic_grading_period_dates()

        elif index == 1: # Student List
            self.sectionObj.populate_sections(self.ui.cmb_studSection, '', True, teacherid=self.teacherid)
            self.display_student_cards()
            self.display_student_info()

            round_progressbar = CircularProgress()
            lesson_count = Lesson().count(self.GRADING_PERIOD)
            round_progressbar.set_value(value=8, max_value=lesson_count, custom_text=f"8/{lesson_count}")
            layout = self.ui.layout_stud_lesson_progress

            while layout.count():
                item = layout.takeAt(0)
                if item.widget():
                    item.widget().deleteLater()

            layout.addWidget(round_progressbar)

        elif index == 2: # Lesson
            self.ui.txtSearchLesson.clear()
            self.displayLessons()

        elif index == 3: # Quiz
            self.app.utility.populate_gradingperiod_pulldown(self.ui.cbGradingPeriod, self.ui.cbLessonName, default_gp=self.GRADING_PERIOD)
            self.display_quiz()

        elif index == 4: # Sections
            self.display_section_info()
            
            sectionName = self.ui.comboBox_Section.currentText().strip()
            self.ui.btnSectionDelete.setEnabled(True)
            
            if not sectionName:
                self.ui.btnSectionDelete.setEnabled(False)

        elif index == 5: # Reports
            self.get_dynamic_grading_period_dates()

            query = """
                SELECT
                    ROW_NUMBER() OVER (ORDER BY school_year DESC) AS idx,
                    school_year
                FROM (
                    SELECT DISTINCT school_year
                    FROM cai.tbl_student_info
                ) sub
                ORDER BY idx
            """
            self.app.utility.populate_pulldown(self.ui.cmb_school_year_2, query)
            self.app.utility.populate_pulldown(self.ui.cmb_school_year_3, query)

            query = """
                SELECT gpid, gpname
                FROM cai.tbl_grading_period;
            """
            self.app.utility.populate_pulldown(self.ui.comboBox_ReportsGradingPeriod, query, default_value=self.GRADING_PERIOD)
            self.app.utility.populate_pulldown(self.ui.cb_gp_quiz_idv, query, default_value=self.GRADING_PERIOD)

            gpid = self.ui.comboBox_ReportsGradingPeriod.currentData()

            query = """
                SELECT
                    lesson_id
                    ,title
                FROM cai.tbl_lessons
                WHERE gradingperiod = %s
                ORDER BY chapter, lessonnum ASC
            """
            self.app.utility.populate_pulldown(self.ui.comboBox_ReportsLesson, query, params=(gpid,))

            self.ui.label_student_icon.setPixmap(QPixmap(u":/Images/Images/profile.png"))
            self.ui.label_student_name.clear()
            self.ui.label_average_percentage.setText("0%")
            self.ui.btnPrintQuizScores.setEnabled(False)
            self.initialize_table_quiz_score_idv()
            self.handle_report_student_idv()

        elif index == 6: # Users
            self.ui.txt_search_user.clear()
            self.displayUsers()

        elif index == 7: # Utilities
            self.displayAuditTrail()
            self.displayArchive()
            self.get_dynamic_grading_period_dates()
            self.display_grading_periods()
            self.display_passing_score()

    def update_clock(self):
        now = QDateTime.currentDateTime()
        timeNow = now.toString("hh:mm AP")
        time, ap = timeNow.split()
        self.ui.label_month.setText(now.toString("MMM").upper())
        self.ui.label_day.setText(now.toString("d"))
        self.ui.label_time.setText(time)
        self.ui.label_timeAP.setText(ap)

    def logout(self):
        confirm_msg = f"Are you sure you want to log out?"
        result = CustomMessageBox.question(self.home_win, "Confirm Logout", confirm_msg)

        if result == CustomMessageBox.Yes:
            self.user_settings.clear()
            self.user_settings.sync()

            # Use [:] to create a snapshot of the list to avoid iteration errors
            for widget in QApplication.topLevelWidgets()[:]:
                widget.close()

            self.login_win.txtUsername.clear()
            self.login_win.txtPassword.clear()
            self.login_win.txtUsername.setFocus()

            self.login_win.show()

        else:
            return

    def load_fonts(self):
        path = self.app.utility.get_resource_path(os.path.join("..", "fonts"))
        loaded_count = 0

        if os.path.exists(path):
            for f in os.listdir(path):
                if f.endswith((".ttf", ".otf")):
                    font_path = os.path.join(path, f)
                    font_id = QFontDatabase.addApplicationFont(font_path)

                    if font_id != -1:
                        loaded_count += 1
                    else:
                        self.app.logger.error(f"Failed to load font: {f}")

            if loaded_count > 0:
                self.app.logger.info(f"{loaded_count} font(s) loaded successfully.")
            else:
                self.app.logger.warning(f"Font folder found, but no valid fonts were loaded.")
        else:
            self.app.logger.warning(f"Font directory not found at: {path}")

    def add_user(self, user):

        if AddUserDialog(user).exec() == QDialog.DialogCode.Accepted:
            self.displayUsers()

    def update_user(self, user:dict, mode:int=1):
        """
        Args:
            user (dict): The current user
            mode (int):
            1. User is updating his/her information.
            2. User is updating the information of other user.
        """

        if mode == 1:
            if EditUserDialog(user, user["school_id"], mode).exec() == QDialog.DialogCode.Accepted:
                self.logout()

        else: # mode = 2
            selection_model = self.ui.table_users.selectionModel()

            if not selection_model:
                CustomMessageBox.information(self.home_win, "Empty Table", f"No records found to update.")
                return

            if not selection_model.hasSelection():
                CustomMessageBox.information(self.home_win, "No Selection", f"Select a user to update.")
                return

            selected_indices = selection_model.selectedRows()

            if selected_indices:
                row_index = selected_indices[0].row()
                model     = self.ui.table_users.model()
                school_id = model.index(row_index, 1).data()

                if EditUserDialog(user, school_id, mode).exec() == QDialog.DialogCode.Accepted:
                    self.displayUsers()

    def register_student(self):
        studDialog = AddNewStudentDialog()

        if studDialog.exec() == QDialog.DialogCode.Accepted:
            self.display_student_cards()

    def display_student_cards(self, text=''):
        # Ensure 'text' is always a string, defaulting to the textbox if empty
        if not text:
            text = self.ui.txt_classList_search.text().strip()

        schoolYear = self.ui.cmb_school_year.currentText()
        sectionid = self.ui.cmb_studSection.currentData()
        params = (schoolYear, sectionid, text)

        self.last_selected_card = None

        # UI Optimization: Stop painting until the loop is done
        self.ui.scrollArea_classlist.setUpdatesEnabled(False)

        try:
            # Clear layout safely (including previous spacers)
            while self.card_layout.count():
                item = self.card_layout.takeAt(0)
                widget = item.widget()
                if widget:
                    # Disconnect signals to be extra safe
                    try: widget.clicked.disconnect()
                    except: pass
                    widget.setParent(None)
                    widget.deleteLater()

            self.cards.clear()

            stud     = Student()
            students = stud.refresh_student_cards(params, self.user)

            count = len(students)
            self.ui.label_totalStudCount.setText(f"{count} {'Student' if count <= 1 else 'Students'}")

            male_row = 0
            female_row = 0

            for index, row in enumerate(students):
                sid, f_name, m_name, l_name, _, sectionName, gender, _, img_data = row

                pixmap = None
                if img_data:
                    image = QImage.fromData(bytes(img_data))
                    if not image.isNull():
                        pixmap = QPixmap.fromImage(image)

                full_name = self.app.utility.formatFullname(f_name, m_name, l_name)
                card = CardStudent(full_name, sid, pixmap, sectionName, gender)
                card.clicked.connect(self.handle_card_selection)

                gender_clean = str(gender).strip().upper()

                if "MALE" == gender_clean:
                    row_idx = male_row
                    col_idx = 0  # Column 0: Left (Male)
                    male_row += 1
                else:
                    row_idx = female_row
                    col_idx = 1  # Column 1: Right (Female)
                    female_row += 1

                self.card_layout.addWidget(card, row_idx, col_idx)
                self.cards.append(card)

                self.display_student_info()

        finally:
            # Resume painting the UI and force a refresh
            self.ui.scrollArea_classlist.setUpdatesEnabled(True)
            self.ui.scrollArea_classlist.update()

    def display_student_info(self, clicked_card=None, student_id=None):
        if clicked_card and not isValid(clicked_card):
            return

        sid = lname = fname = mname = section = gender = contact_person = contact_num = "N/A"
        street_address = barangay = city_mun = province = region = ""

        if not clicked_card and not student_id:
            self.ui.label_section.setText(section)
            self.ui.label_studentCount.setText('0')
            self.ui.label_boyCount.setText('0')
            self.ui.label_girlCount.setText('0')

            self.ui.label_studentId.setText(f"{sid}")
            self.ui.label_studentLastName.setText(f"{lname}")
            self.ui.label_studentFirstName.setText(f"{fname}")
            self.ui.label_studentMiddleName.setText(f"{mname}")
            self.ui.label_studentGender.setText(f"{gender}")

            self.ui.label_contact_person.setText(f"{contact_person}")
            self.ui.label_contact_number.setText(contact_num)

            self.app.utility.animate_slide(self.ui.InformationPanel, show=False, direction="right")

            return

        studDialog = AddNewStudentDialog()
        total, boys, girls = studDialog.update_section_stats(student_id)
        selected_row = studDialog.refresh_student_info(student_id)
        self.last_selected_card = None # Reset

        if selected_row:
            (sid, lname, fname, mname, section, gender, *_, contact_person, contact_num, 
             street_address, barangay, city_mun, province, region, _) = selected_row

        # Unselect the previous card
        if self.last_selected_card:
            # shiboken.isValid(obj) checks if the C++ object still exists
            if isValid(self.last_selected_card):
                self.last_selected_card.set_selected(False)
            else:
                # If it's gone, clear the reference
                self.last_selected_card = None

        # Select the new card
        if clicked_card:
            clicked_card.set_selected(True)
            self.last_selected_card = clicked_card

        self.ui.label_section.setText(section)
        self.ui.label_studentCount.setText(f"{total}")
        self.ui.label_boyCount.setText(f"{boys}")
        self.ui.label_girlCount.setText(f"{girls}")

        self.ui.label_studentId.setText(f"{sid}")
        self.ui.label_studentLastName.setText(f"{lname}")
        self.ui.label_studentFirstName.setText(f"{fname}")
        self.ui.label_studentMiddleName.setText(f"{mname}")
        self.ui.label_studentGender.setText(f"{gender}")

        self.ui.label_contact_person.setText(f"{contact_person}")
        contact_num = self.app.utility.format_phone_number(str(contact_num))
        self.ui.label_contact_number.setText(contact_num)
        addr_parts = [street_address, barangay, city_mun, province, region]
        full_address = ", ".join(p for p in addr_parts if p)
        self.ui.label_full_address.setText(full_address)

        self.app.utility.animate_slide(self.ui.InformationPanel, show=True, direction="right")

    def edit_student(self, user):
        student_id = self.ui.label_studentId.text().strip()

        if self.app.utility.isEmpty(student_id):
            CustomMessageBox.warning(self.home_win, "Warning", f"Select a student to update the information.")
            return

        editor = StudentEditorDialog(user, student_id)

        if editor.exec() == QDialog.DialogCode.Accepted:
            self.display_student_cards()
            CustomMessageBox.success(self.home_win, "Updated", f"Student {student_id} information has been updated.")

    def print_student_list(self):

        if self.ui.gridLayout_stud_card.count() == 0:
            CustomMessageBox.information(self.home_win, "Empty Class", "No students found in this section.")
            return

        section_id = self.ui.cmb_studSection.currentData()
        section_name = self.ui.cmb_studSection.currentText()
        default_filename = f"Student_List.pdf"

        if section_id:
            default_filename = f"Class_List_{section_name.replace(' ', '_')}.pdf"

        # Open File Dialog to pick where to save the PDF
        output_pdf_path, _ = QFileDialog.getSaveFileName(
            self.home_win, "Save PDF Report", default_filename, "PDF Files (*.pdf)"
        )

        if output_pdf_path:
            reporter = StudentListReporter()
            success, message = reporter.generate_studentlist_report(section_id, output_pdf_path)

            if success:
                CustomMessageBox.success(self.home_win, "Success", message)

            else:
                CustomMessageBox.critical(self.home_win, "Error", message)

    def delete_student(self, user):
        # Gather all selected student IDs
        selected_ids = [
            card.label_studentid.text()
            for card in self.cards
            if isValid(card) and bool(card.property("selected"))
        ]

        if not selected_ids:
            CustomMessageBox.warning(self.home_win, "Warning", "Please select at least one student card to delete.")
            return

        # Confirm deletion with the user
        count       = len(selected_ids)
        confirm_msg = "Are you sure you want to delete this student?\n\n" + "\n".join(selected_ids)

        if count > 1:
            confirm_msg = "Are you sure you want to delete these students?\n\n" + "\n".join(selected_ids)

        confirm = CustomMessageBox.question(self.home_win, "Confirm Delete", confirm_msg)

        if confirm == CustomMessageBox.Yes:
            stud = Student()

            # Pass the list (converted to tuple) to your DB method
            if stud.delete_student(tuple(selected_ids), user):
                self.display_student_cards()
                self.display_student_info() # Reset labels
                CustomMessageBox.success(self.home_win, "Deleted", f"Successfully removed {count} students.")
            else:
                CustomMessageBox.warning(self.home_win, "Error", "Could not delete students from the database.")

    def register_section(self):
        self.is_dark_mode = self.app_settings.value("dark_mode", False, type=bool)

        if self.is_dark_mode:
            self.sectionObj.setStyleSheet(Dark_Theme.section_reg_dialog)
        else:
            self.sectionObj.setStyleSheet(Light_Theme.section_reg_dialog)

        self.sectionObj.txtSectionName.clear()
        self.sectionObj.cmb_teacher.setCurrentIndex(0)

        if self.sectionObj.exec() == QDialog.DialogCode.Accepted:
            self.sectionObj.populate_sections(self.ui.comboBox_Section, '', False)
            self.display_section_info()

    def display_section_info(self):
        section_id = self.ui.comboBox_Section.currentData()

        if section_id:
            stud = Student()
            new_model = stud.refresh_student_table(section_id)

            if new_model:
                self.ui.table_section.setModel(new_model)

        else:
            self.ui.table_section.setModel(QStandardItemModel())

        self.ui.table_section.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.ui.table_section.sortByColumn(-1, Qt.AscendingOrder)
        _, class_adviser = self.sectionObj.get_adviser(section_id)
        self.ui.label_Adviser.setText(class_adviser)

    def delete_selected_sections(self):
        sectionId   = self.ui.comboBox_Section.currentData()
        sectionName = self.ui.comboBox_Section.currentText()
        dialog      = CustomMessageBox.question(self.home_win, "Delete Section",
                             f"Deleting ({sectionName}) section will also remove all associated students.\nDo you want to continue?")

        if dialog == CustomMessageBox.Yes:
            self.sectionObj.delete_section(sectionId, sectionName)
            self.sectionObj.populate_sections(self.ui.comboBox_Section, '', False)
            self.display_section_info()

    def section_edit(self):
        from App.SectionDialog import SectionAdviserEditor
        section_id        = self.ui.comboBox_Section.currentData()
        school_id, _      = self.sectionObj.get_adviser(section_id)
        sectionEditor     = SectionAdviserEditor(self.sectionObj, section_id, school_id)
        self.is_dark_mode = self.app_settings.value("dark_mode", False, type=bool)

        if self.is_dark_mode:
            sectionEditor.setStyleSheet(Dark_Theme.section_edit_dialog)
        else:
            sectionEditor.setStyleSheet(Light_Theme.section_edit_dialog)

        sectionEditor.exec()

        _, class_adviser = self.sectionObj.get_adviser(section_id)
        self.ui.label_Adviser.setText(class_adviser)

    def handle_card_selection(self, clicked_card, student_id):
        # Check if the Control key is currently held down
        modifiers = QGuiApplication.keyboardModifiers()
        is_ctrl_pressed = modifiers == Qt.KeyboardModifier.ControlModifier

        if is_ctrl_pressed:
            # Toggle selection for the clicked card (Multi-select mode)
            current_state = clicked_card.property("selected")
            clicked_card.set_selected(not current_state)
        else:
            # Single select mode: Unselect all other cards first
            for card in self.cards:
                if card != clicked_card:
                    card.set_selected(False)
            # Select the clicked card
            clicked_card.set_selected(True)

        # Always update the info panel with the most recent click
        self.display_student_info(clicked_card, student_id)

    def displayLessons(self, searchText:str=""):
        lesson = Lesson()
        model, row_pixmaps = lesson.retrieve_lessons_table(searchText)

        if model:
            self.ui.table_lesson.setModel(model)

            for row in row_pixmaps:
                index     = model.index(row, 1)
                cell_data = model.data(index, Qt.ItemDataRole.DecorationRole)
                label_img = QLabel(pixmap=cell_data)
                label_img.setAlignment(Qt.AlignmentFlag.AlignCenter)
                container = QWidget()
                container.setStyleSheet("background: transparent;")
                layout = QHBoxLayout(container)
                layout.addWidget(label_img)
                layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
                layout.setContentsMargins(0, 0, 0, 0)
                model.setData(index, None, Qt.ItemDataRole.DecorationRole)
                self.ui.table_lesson.setIndexWidget(index, container)

            # --- CONNECT THE DOUBLE CLICK SIGNAL ---
            # Disconnect old connection safely to prevent stacking event behaviors
            try:
                self.ui.table_lesson.doubleClicked.disconnect()
            except TypeError:
                pass # Thrown if it wasn't connected before; safe to ignore

            # Connect to your new handler function
            self.ui.table_lesson.doubleClicked.connect(self.view_lesson)
            # ----------------------------------------

            self.ui.table_lesson.setColumnHidden(0, True)
            header = self.ui.table_lesson.horizontalHeader()
            header.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
            header.setSectionResizeMode(1, QHeaderView.ResizeMode.ResizeToContents)
            header.setSectionResizeMode(2, QHeaderView.ResizeMode.ResizeToContents)
            self.ui.table_lesson.verticalHeader().setVisible(False)
            self.ui.table_lesson.sortByColumn(-1, Qt.AscendingOrder)

            suffix = "item" if model.rowCount() <= 1 else "items"
            self.ui.label_lessonTotalCount.setText(f"{model.rowCount()} {suffix}")

    def view_lesson(self):
        selection = self.ui.table_lesson.selectionModel()

        if not selection:
            CustomMessageBox.information(self.home_win, "Empty Table", "No lesson to view.")
            return

        if not selection.hasSelection():
            CustomMessageBox.information(self.home_win, "No Selection", "Select a lesson to view.")
            return

        # Get the index of the first selected row
        selected_row_index = selection.selectedRows()[0].row()
        model = self.ui.table_lesson.model()

        # Column 0 is lesson_id (Hidden), Column 2 is Lesson Title
        lesson_id = model.index(selected_row_index, 0).data()
        lesson_title = model.index(selected_row_index, 2).data()

        if not lesson_id:
            return

        lesson_obj = Lesson()
        # Unpack the 8-tuple from retrieve_lesson_info method
        info = lesson_obj.retrieve_lesson_info(lesson_id)
        path_str = info[5] # path_str is the 6th element

        if path_str:
            file_to_open = lesson_obj.get_absolute_lesson_path(path_str)

            if file_to_open.exists():
                from App.Tools import WickPlayer
                self.lesson_window = WickPlayer(str(file_to_open))
                self.lesson_window.show()
            else:
                CustomMessageBox.warning(self.home_win, "File Not Found",
                                    f"The file does not exist at:\n{file_to_open}")
        else:
            CustomMessageBox.warning(self.home_win, "Missing Path",
                                f"No file path associated with:\n\n{lesson_title}")

    def cbLesson_selection_change(self):
        self.display_quiz()

        if self.ui.label_totalScore.text() in ['', '0', '000']:
            self.ui.checkBoxPublish.setVisible(False)

        else:
            self.ui.checkBoxPublish.setVisible(True)

    def showLessonDialog(self, mode):
        """mode: 1 Add, 2 Edit"""
        lesson_id = None

        if mode == 2:
            selection = self.ui.table_lesson.selectionModel()
            if selection.hasSelection():
                row_index = selection.selectedRows()[0]
                lesson_id = self.ui.table_lesson.model().data(row_index)

            if not lesson_id:
                CustomMessageBox.information(self.home_win, "No Selection", f"Select a lesson to update.")
                return

        lessonDialog = LessonDialog(mode, lesson_id)

        if lessonDialog.exec() == QDialog.DialogCode.Accepted:
            self.displayLessons() # Refresh the main table

    def showQuizDialog(self):
        from App.Quiz import QuizCreatorDialog

        q_num = self.ui.quiz_no.value()
        g_period = self.ui.cbGradingPeriod.currentData()
        lesson_id = self.ui.cbLessonName.currentData()
        diff_level = self.difficulty_group.checkedId()

        quiz = QuizCreatorDialog(q_num, g_period, lesson_id, diff_level)

        if quiz.exec() == QDialog.DialogCode.Accepted:
            self.display_quiz()

    def handle_quiz_filter(self):
        self.ui.cbLessonName.clear()
        selected_period = self.ui.cbGradingPeriod.currentData()

        if selected_period:
            query = """
                SELECT
                    lesson_id
                    ,title
                FROM cai.tbl_lessons
                WHERE gradingperiod = %s
                ORDER BY chapter, lessonnum ASC
            """
            self.app.utility.populate_pulldown(self.ui.cbLessonName, query, params=(selected_period,), add_empty=True)

        self.display_quiz()

    def display_quiz(self):
        q_num = self.ui.quiz_no.value()
        g_period = self.ui.cbGradingPeriod.currentData()
        lesson_id = self.ui.cbLessonName.currentData()
        diff_level = self.difficulty_group.checkedId()

        record_id, record_mc, record_tf, quiz_record, multipliers, scores = Quiz().retrieve_quiz(q_num, g_period, lesson_id, diff_level)
        _, publish = quiz_record
        easy_score, average_score, hard_score, total_score = scores

        self.ui.label_totalScore.setText(f"{total_score}")
        score_per_level = ""

        match diff_level:
            case 1:
                score_per_level = f"{easy_score}"
            case 2:
                score_per_level = f"{average_score}"
            case 3:
                score_per_level = f"{hard_score}"

        self.ui.label_scoreperlevel.setText(score_per_level)
        self.ui.checkBoxPublish.setChecked(publish)

        self.ui.multiplier_easy.setText('1')
        self.ui.multiplier_average.setText('1')
        self.ui.multiplier_hard.setText('1')

        if multipliers:
            self.ui.multiplier_easy.setText(f'{multipliers[4]}')
            self.ui.multiplier_average.setText(f'{multipliers[5]}')
            self.ui.multiplier_hard.setText(f'{multipliers[6]}')

        layout_id = self.ui.verticalLayout_11
        layout_mc = self.ui.verticalLayout_12
        layout_tf = self.ui.verticalLayout_13

        for layout in [layout_id, layout_mc, layout_tf]:
            layout.setAlignment(Qt.AlignmentFlag.AlignTop)
            layout.setSpacing(5)

        self.clear_layout(layout_id)
        self.clear_layout(layout_mc)
        self.clear_layout(layout_tf)

        for row in record_id:
            card = CardQuiz("Identification")
            card.idKey = row["idkey"]
            card.itemno = row["itemno"]
            card.question = row["question"]
            card.answer = row["correct_answer"]
            card.imageQ = row["imagequestion"]
            card.displayAttributes()

            layout_id.addWidget(card)

        for row in record_mc:
            card = CardQuiz("Mutiple Choice")
            card.idKey = row["mckey"]
            card.itemno = row["itemno"]
            card.question = row["question"]
            card.choices = f"A. {row["choice_a"]}\nB. {row["choice_b"]}\nC. {row["choice_c"]}"
            card.answer = row["correct_answer"]
            card.imageQ = row["imagequestion"]
            card.displayAttributes()

            layout_mc.addWidget(card)

        for row in record_tf:
            card = CardQuiz("True or False")
            card.idKey = row["tfkey"]
            card.itemno = row["itemno"]
            card.question = row["question"]
            card.answer = row["correct_answer"]
            card.imageQ = row["imagequestion"]
            card.displayAttributes()

            layout_tf.addWidget(card)

    def clear_layout(self, layout):
        while layout.count():
            item = layout.takeAt(0)
            if widget := item.widget():
                widget.deleteLater()

    def handle_level_click(self, idx):
        self.display_quiz()

    def save_quiz_publishing(self, checked):
        lessonId = self.ui.cbLessonName.currentData()

        if self.ui.label_totalScore.text() == "0" or not lessonId:
            return

        try:

            if checked:
                sql = """
                    UPDATE cai.tbl_quiz
                    SET PUBLISH = CASE
                        WHEN quiznumber = %s AND gradingperiod = %s AND lessonid = %s THEN true
                        ELSE false
                    END;
                """
                self.app.db_tools.execute_query(sql, (self.ui.quiz_no.value(), self.ui.cbGradingPeriod.currentData(), lessonId))
                CustomMessageBox.information(self.home_win, "Publishing", "This quiz is published. Students can see this.")

            else:
                sql = """
                    UPDATE cai.tbl_quiz
                    SET PUBLISH = false
                    WHERE quiznumber = %s AND gradingperiod = %s AND lessonid = %s;
                """

                self.app.db_tools.execute_query(sql, (self.ui.quiz_no.value(), self.ui.cbGradingPeriod.currentData(), lessonId))
                CustomMessageBox.information(self.home_win, "Publishing", "This quiz is unpublished. Students cannot see this.")

        except Exception as e:
            print(f"Error saving to database: {e}")

    def displayUsers(self, text:str = ''):
        staff = Staff()
        model = staff.get_user_model(text)

        if model:
            self.ui.table_users.setModel(model)
            self.ui.table_users.sortByColumn(-1, Qt.AscendingOrder)

            header = self.ui.table_users.horizontalHeader()
            header.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
            header.setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)

    def delete_user(self, user):
        selection = self.ui.table_users.selectionModel()

        if not selection:
            CustomMessageBox.information(self.home_win, "Empty Table", "No records to delete.")
            return

        if not selection.hasSelection():
            CustomMessageBox.information(self.home_win, "No Selection", "Select a user to delete.")
            return

        # Get the index of the first selected row
        selected_row_index = selection.selectedRows()[0].row()
        model      = self.ui.table_users.model()
        school_id  = model.index(selected_row_index, 1).data()
        firstname  = model.index(selected_row_index, 2).data()
        middlename = model.index(selected_row_index, 3).data()
        lastname   = model.index(selected_row_index, 4).data()

        confirm_msg = f"Are you sure you want to delete this user?\n\n{self.app.utility.formatFullname(firstname, middlename, lastname)}"
        confirm     = CustomMessageBox.question(self.home_win, "Confirm Deletion", confirm_msg)

        if confirm == CustomMessageBox.Yes:
            staff = Staff()
            staff.archive_and_delete_staff(user, school_id)
            self.displayUsers()

    def displayAuditTrail(self):
        sql = """
            SELECT
                user_id AS "User Id",
                username AS "User Name",
                TO_CHAR(date_logged, 'YYYY/MM/DD, HH12:MI AM') AS "Date Logged",
                action AS "Action"
            FROM cai.tbl_audit_trail
            ORDER BY date_logged DESC
        """
        cursor, conn = self.app.db_tools.retrieve_records(sql)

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

            self.ui.table_AuditTrail.setModel(model)
            self.ui.table_AuditTrail.sortByColumn(-1, Qt.AscendingOrder)

            header = self.ui.table_AuditTrail.horizontalHeader()
            header.setMinimumSectionSize(170)
            header.setSectionResizeMode(3, QHeaderView.ResizeMode.ResizeToContents)

        if conn: conn.close()

    def displayArchive(self):
        sql = """
            SELECT
                school_year AS "School Year",
                studentid AS "Student ID",
                lastname AS "Last Name",
                firstname AS "First Name",
                middlename AS "Middle Name",
                sectionid AS "Section ID",
                gender AS "Gender",
                contact_person AS "Contact Person",
                contact_number AS "Contact Number",
                TO_CHAR(archived_at, 'YYYY/MM/DD, HH12:MI AM') AS "Date Archived",
                archived_by AS "Archived By"
            FROM cai.TBL_STUDENT_INFO_ARCHIVE
            ORDER BY archived_at DESC
        """
        cursor, conn = self.app.db_tools.retrieve_records(sql)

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

            self.ui.table_student_archive.setModel(model)
            self.ui.table_student_archive.sortByColumn(-1, Qt.AscendingOrder)
            header = self.ui.table_student_archive.horizontalHeader()
            header.setSectionResizeMode(QHeaderView.ResizeMode.ResizeToContents)

        if conn: conn.close()

    def handle_grading_period_change(self):
        """Fires when Grading Period changes. Updates lessons without loops."""
        selected_period = self.ui.comboBox_ReportsGradingPeriod.currentData()

        if selected_period:
            query = """
                SELECT lesson_id, title
                FROM cai.tbl_lessons
                WHERE gradingperiod = %s
                ORDER BY chapter, lessonnum ASC
            """
            self.app.utility.populate_pulldown(self.ui.comboBox_ReportsLesson, query, params=(selected_period,))

            self.handle_report_stud_prog_filter()

    def handle_report_stud_prog_filter(self, *args):
        """
            Fires to compute and display the final dataset inside the QTableView.
        """
        sectionid = self.ui.comboBox_ReportsSection.currentData()
        selected_period = self.ui.comboBox_ReportsGradingPeriod.currentData()
        lessonid = self.ui.comboBox_ReportsLesson.currentData()
        quiz_no = self.ui.spin_quiz_no.value()

        model, rows_completed = Quiz().retrieve_QuizCompletionStatus(sectionid, quiz_no, selected_period, lessonid, self.ui.cmb_school_year_2.currentText())

        if model:
            self.ui.table_quizcompletionstat.setModel(model)

            for row in rows_completed:
                status_label = QLabel("Completed", self.ui.table_quizcompletionstat)
                status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
                status_label.setStyleSheet("""
                    QLabel {
                        color: #0b1f10;
                        background-color: rgb(145, 234, 168);
                        border-radius: 15px;
                        min-height: 30px;
                        max-height: 30px;
                        padding: 0px 20px;
                    }
                """)
                container = QWidget()
                container.setStyleSheet("background: transparent;")

                layout = QHBoxLayout(container)
                layout.addWidget(status_label)
                layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
                layout.setContentsMargins(0, 0, 0, 0)
                index = model.index(row, 3)
                self.ui.table_quizcompletionstat.setIndexWidget(index, container)

            self.ui.table_quizcompletionstat.sortByColumn(-1, Qt.AscendingOrder)
            header = self.ui.table_quizcompletionstat.horizontalHeader()
            header.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)

    def handle_report_student_idv(self):
        # Reset selection state since the underlying model/data is changing
        self.reports_selectedRow_idv = None
        school_year = self.ui.cmb_school_year_3.currentText()
        text = self.ui.txt_search_score_idv.text().strip()

        new_model = Student().search_student(school_year, text)
        self.ui.table_student_score_idv.sortByColumn(-1, Qt.AscendingOrder)
        self.ui.table_quiz_score_idv.sortByColumn(-1, Qt.AscendingOrder)

        if new_model:
            self.ui.table_student_score_idv.setModel(new_model)
            header = self.ui.table_student_score_idv.horizontalHeader()
            header.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
            self.ui.table_student_score_idv.setColumnHidden(5, True) # Hide 'Gender' column

            # Safely connect the new selection model
            selection_model = self.ui.table_student_score_idv.selectionModel()
            selection_model.currentChanged.connect(self.handle_report_student_click)

    def generate_quizscores_report(self):
        if self.reports_selectedRow_idv == None:
            return

        row = self.reports_selectedRow_idv
        studentId = row.siblingAtColumn(0).data()
        remarks = self.ui.plainTextEdit_remarks.toPlainText()

        now = QDateTime.currentDateTime()
        dateNow = now.toString("yyyy-MM-dd")

        # Open File Dialog to pick where to save the PDF
        default_filename = f"Quiz_Report_{studentId}_{dateNow}.pdf"
        output_pdf_path, _x = QFileDialog.getSaveFileName(
            self.home_win, "Save PDF Report", default_filename, "PDF Files (*.pdf)"
        )

        if not output_pdf_path:
            return

        reporter = QuizReporter()
        success, message = reporter.generate_quizscores_report(studentId, remarks, output_pdf_path)

        if success:
            printers = CrossPlatformPrinter().get_available_printers()

            if printers:
                _success, _message = CrossPlatformPrinter().send_to_printer(output_pdf_path)
                message = f"{message}\n\n{_message}"

            CustomMessageBox.success(self.home_win, "Success", message)

        else:
            CustomMessageBox.critical(self.home_win, "Error", message)

    def cb_gp_quiz_idv_selectionChanged(self):
        model = self.ui.table_student_score_idv.selectionModel()

        if not model:
            return
        
        selected_rows = model.selectedRows()

        if selected_rows:
            # Get index of the first selected row
            row_index = selected_rows[0]
            self.handle_report_student_click(row_index)

    def handle_report_student_click(self, row=None):

        if row is None or not row.isValid():
            # Optional: Clear student details UI here if nothing is selected
            self.ui.label_student_name.setText("")
            self.ui.label_average_percentage.setText("0%")
            self.ui.btnPrintQuizScores.setEnabled(False)
            return

        self.reports_selectedRow_idv = row

        gradingperiod = self.ui.cb_gp_quiz_idv.currentData()
        studentId     = row.siblingAtColumn(0).data()
        lastName      = row.siblingAtColumn(1).data()
        firstName     = row.siblingAtColumn(2).data()
        middleName    = row.siblingAtColumn(3).data()

        stud_name = self.app.utility.formatFullname(firstName, middleName, lastName)
        self.ui.label_student_name.setText(stud_name)

        stud   = Student()
        size   = self.ui.label_student_icon.width()
        pixmap = stud.get_student_picture(studentId, True, size)
        self.ui.label_student_icon.setPixmap(pixmap)

        buffer = QBuffer()
        size   = 200
        pixmap = stud.get_student_picture(studentId, False, size)
        buffer.open(QIODevice.OpenModeFlag.WriteOnly)
        pixmap.save(buffer, "PNG")
        base64_data = base64.b64encode(buffer.data().data()).decode("utf-8")

        if self.is_dark_mode:
            self.ui.label_student_icon.setStyleSheet("""
                QLabel {
                    background: transparent;
                    border-radius: 8px;
                }
                """ + Dark_Theme.tool_tip + """
            """)

        else:
            self.ui.label_student_icon.setStyleSheet("""
                QLabel {
                    background: transparent;
                    border-radius: 8px;
                }
                """ + Light_Theme.tool_tip + """
            """)

        self.ui.label_student_icon.setToolTip(f'<img src="data:image/png;base64,{base64_data}" width="{size}" height="{size}">')

        model, average_percentage = Quiz().get_scores(studentId, gradingperiod)

        if model:
            self.ui.table_quiz_score_idv.setModel(model)
            header = self.ui.table_quiz_score_idv.horizontalHeader()
            header.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
            self.ui.table_quiz_score_idv.sortByColumn(-1, Qt.AscendingOrder)

            header.setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)
            header.setSectionResizeMode(2, QHeaderView.ResizeMode.ResizeToContents)
            header.setSectionResizeMode(3, QHeaderView.ResizeMode.ResizeToContents)
            header.setSectionResizeMode(4, QHeaderView.ResizeMode.ResizeToContents)

            if not model.index(0, 1).data():
                self.ui.btnPrintQuizScores.setEnabled(False)
            else:
                self.ui.btnPrintQuizScores.setEnabled(True)

        if average_percentage is not None:
            self.ui.label_average_percentage.setText(f'{average_percentage:.2f}%')
        else:
            self.ui.label_average_percentage.setText('0%')

        lesson_count = Lesson().count(gradingperiod)
        self.ui.label_lessons_prog.setText(f"0/{lesson_count}")

        self.ui.plainTextEdit_remarks.clear()

    def get_dynamic_grading_period_dates(self):
        today, base_year, next_year = self.app.utility.get_dynamic_school_year_dates()

        self.ui.label_SY.setText(f"School Year {base_year}-{next_year}")
        self.ui.spinBox_SY_start.setValue(base_year)
        self.ui.spinBox_SY_end.setValue(next_year)

        query = """
            SELECT
                ROW_NUMBER() OVER (ORDER BY school_year DESC) AS idx,
                school_year
            FROM (
                SELECT DISTINCT school_year
                FROM cai.tbl_student_info
            ) sub
            ORDER BY idx
        """
        self.app.utility.populate_pulldown(self.ui.cmb_school_year, query)

        quarters = []

        if self.gradingperiod_group.checkedId() == 1:
            sql = """
                SELECT gpid, gpname, startdate, enddate
                FROM cai.tbl_grading_period;
            """

            quarters = self.app.db_tools.fetch_all(sql)

        else:
            # Generate the exact 4-Quarter DepEd standard milestones dynamically
            quarters = [
                {"gpid": 1, "startdate": f"{base_year}-06-16", "enddate": f"{base_year}-08-22"},
                {"gpid": 2, "startdate": f"{base_year}-08-26", "enddate": f"{base_year}-10-24"},
                {"gpid": 3, "startdate": f"{base_year}-11-03", "enddate": f"{next_year}-01-23"},
                {"gpid": 4, "startdate": f"{next_year}-01-26", "enddate": f"{next_year}-03-20"}
            ]

        # Determine and display the active grading period
        active_quarter = "Off-season / Break"
        is_break = True

        for row in quarters:
            start_date = QDate.fromString(str(row['startdate']), "yyyy-MM-dd")
            end_date = QDate.fromString(str(row['enddate']), "yyyy-MM-dd")

            if start_date <= today <= end_date:
                suffix = {1: "st", 2: "nd", 3: "rd"}.get(row['gpid'], "th")
                active_quarter = f"{row['gpid']}{suffix} Grading Period"
                self.GRADING_PERIOD = row['gpid']
                is_break = False
                break

        self.ui.label_gradingperiod.setText(active_quarter)

        qss = 'font: 10pt "Inter Medium"; border-radius: 12px; padding: 0px 10px 0px;'

        if is_break:
            qss += 'background-color: #E5254B; color: white;'
            self.ui.label_gradingperiod.setStyleSheet(qss)
        else:
            qss += 'background-color: #038100; color: white;'
            self.ui.label_gradingperiod.setStyleSheet(qss)

        return quarters

    def saveSchoolYear_gradingPeriod(self):
        sql = ""
        params = []

        ui_schedule = {
            1: {"start": self.ui.dateEdit_firstgrading_start.date().toPython(), "end": self.ui.dateEdit_firstgrading_end.date().toPython()},
            2: {"start": self.ui.dateEdit_secondgrading_start.date().toPython(), "end": self.ui.dateEdit_secondgrading_end.date().toPython()},
            3: {"start": self.ui.dateEdit_thirdgrading_start.date().toPython(), "end": self.ui.dateEdit_thirdgrading_end.date().toPython()},
            4: {"start": self.ui.dateEdit_fourthgrading_start.date().toPython(), "end": self.ui.dateEdit_fourthgrading_end.date().toPython()},
        }

        for gpid, dates in ui_schedule.items():
            sql += """
                UPDATE cai.tbl_grading_period
                SET startdate = %s, enddate = %s
                WHERE gpid = %s;
            """
            params.extend([dates["start"], dates["end"], gpid])

        if sql:
            err = self.app.db_tools.execute_query(sql, tuple(params))

            if not err:
                CustomMessageBox.success(self.home_win, "Successful", "School year and grading period are saved.")

            else:
                CustomMessageBox.critical(self.home_win, "Failed", "Unable to save school year and grading period.")

    def display_grading_periods(self):
        sql = """
            SELECT gpid, gpname, startdate, enddate
	        FROM cai.tbl_grading_period;
        """

        rows = self.app.db_tools.fetch_all(sql)

        if rows:
            for row in rows:
                start = QDate.fromString(str(row['startdate']), "yyyy-MM-dd")
                end = QDate.fromString(str(row['enddate']), "yyyy-MM-dd")

                if row['gpid'] == 1:
                    self.ui.dateEdit_firstgrading_start.setDate(start)
                    self.ui.dateEdit_firstgrading_end.setDate(end)

                elif row['gpid'] == 2:
                    self.ui.dateEdit_secondgrading_start.setDate(start)
                    self.ui.dateEdit_secondgrading_end.setDate(end)

                elif row['gpid'] == 3:
                    self.ui.dateEdit_thirdgrading_start.setDate(start)
                    self.ui.dateEdit_thirdgrading_end.setDate(end)

                else:
                    self.ui.dateEdit_fourthgrading_start.setDate(start)
                    self.ui.dateEdit_fourthgrading_end.setDate(end)

    def handle_gp_click(self, idx):
        if idx == 1:
            self.ui.widget_SY_body_2.setEnabled(True)
            self.display_grading_periods()

        elif idx == 2:
            schedule = self.get_dynamic_grading_period_dates()

            for row in schedule:
                start = QDate.fromString(str(row['startdate']), "yyyy-MM-dd")
                end = QDate.fromString(str(row['enddate']), "yyyy-MM-dd")

                if row['gpid'] == 1:
                    self.ui.dateEdit_firstgrading_start.setDate(start)
                    self.ui.dateEdit_firstgrading_end.setDate(end)

                elif row['gpid'] == 2:
                    self.ui.dateEdit_secondgrading_start.setDate(start)
                    self.ui.dateEdit_secondgrading_end.setDate(end)

                elif row['gpid'] == 3:
                    self.ui.dateEdit_thirdgrading_start.setDate(start)
                    self.ui.dateEdit_thirdgrading_end.setDate(end)

                else:
                    self.ui.dateEdit_fourthgrading_start.setDate(start)
                    self.ui.dateEdit_fourthgrading_end.setDate(end)

            self.ui.widget_SY_body_2.setEnabled(False)

    def display_passing_score(self):
        query = "SELECT passing_score FROM cai.tbl_grading_system WHERE category = 'Quiz';"
        result = self.app.db_tools.fetch_all(query)

        if result:
            passing_score = result[0]['passing_score']
            self.ui.doubleSpinBox_passing.setValue(passing_score)

    def update_passing_score(self):
        new_passing_score = self.ui.doubleSpinBox_passing.value()
        query = "UPDATE cai.tbl_grading_system SET passing_score = %s WHERE category = 'Quiz';"
        err = self.app.db_tools.execute_query(query, (new_passing_score,))

        if not err:
            CustomMessageBox.success(self.home_win, "Update", "Passing score updated successfully.")
        else:
            CustomMessageBox.critical(self.home_win, "Update", "Failed to update passing score.")

    def browse_lessons_csv(self):
        file_dialog = QFileDialog(self.home_win)
        file_dialog.setNameFilter("CSV files (*.csv)")

        csv_path = self.app.utility.get_resource_path(os.path.join("..", "Templates"))
        file_dialog.setDirectory(csv_path)

        if file_dialog.exec():
            selected_files = file_dialog.selectedFiles()

            if selected_files:
                file_path = selected_files[0]
                self.ui.label_lesson_CSV_path.setText(file_path)
                self.load_csv_to_table_view(file_path, self.ui.tableView_LessonsCSV)

    def load_csv_to_table_view(self, file_path, tableView):
        model = QStandardItemModel()

        try:
            with open(file_path, mode='r', encoding='utf-8') as file:
                csv_reader = csv.reader(file)

                headers = next(csv_reader, None)
                if headers:
                    model.setHorizontalHeaderLabels(headers)

                for row_data in csv_reader:
                    row_items = []
                    for field in row_data:
                        item = QStandardItem(field)
                        # Optional: Disable direct cell editing inside the view
                        item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)
                        row_items.append(item)
                    model.appendRow(row_items)

            tableView.setModel(model)
            tableView.resizeColumnsToContents()

        except Exception as e:
            print(f"Error reading or displaying CSV: {e}")

    def import_lessons(self):
        error  = Lesson().add_all_lessons_from_csv(self.ui.label_lesson_CSV_path.text())

        if error:
            CustomMessageBox.warning(self.home_win, "Warning", error)

        else:
            CustomMessageBox.success(self.home_win, "Success", "Successfully imported all the predefined lessons.")

    def initialize_table_quiz_score_idv(self):
        # Reports
        headers = ["QUIZ #", "LESSON TITLE", "SCORE", "PERCENTAGE", "DATE TAKEN"]
        model = QStandardItemModel(0, len(headers))
        model.setHorizontalHeaderLabels(headers)
        self.ui.table_quiz_score_idv.setModel(model)
        self.ui.table_quiz_score_idv.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)


class HomeWindow(QMainWindow):
    RESIZE_MARGIN = 8  # Clickable margin for resizing

    def __init__(self):
        super().__init__()
        self.setMouseTracking(True)
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)

        self.header_widget = None

    def _get_resize_edge(self, pos):
        rect = self.rect()
        x, y = pos.x(), pos.y()
        w, h = rect.width(), rect.height()

        edge = Qt.Edge(0)

        if x <= self.RESIZE_MARGIN:
            edge |= Qt.Edge.LeftEdge
        elif x >= w - self.RESIZE_MARGIN:
            edge |= Qt.Edge.RightEdge

        if y <= self.RESIZE_MARGIN:
            edge |= Qt.Edge.TopEdge
        elif y >= h - self.RESIZE_MARGIN:
            edge |= Qt.Edge.BottomEdge

        return edge

    def _update_cursor_shape(self, edge):
        if not edge or edge == Qt.Edge(0):
            self.setCursor(Qt.CursorShape.ArrowCursor)
            return

        if edge == (Qt.Edge.TopEdge | Qt.Edge.LeftEdge) or edge == (Qt.Edge.BottomEdge | Qt.Edge.RightEdge):
            self.setCursor(Qt.CursorShape.SizeFDiagCursor)
        elif edge == (Qt.Edge.TopEdge | Qt.Edge.RightEdge) or edge == (Qt.Edge.BottomEdge | Qt.Edge.LeftEdge):
            self.setCursor(Qt.CursorShape.SizeBDiagCursor)
        elif edge == Qt.Edge.LeftEdge or edge == Qt.Edge.RightEdge:
            self.setCursor(Qt.CursorShape.SizeHorCursor)
        elif edge == Qt.Edge.TopEdge or edge == Qt.Edge.BottomEdge:
            self.setCursor(Qt.CursorShape.SizeVerCursor)
        else:
            self.setCursor(Qt.CursorShape.ArrowCursor)

    def mouseMoveEvent(self, event):
        pos = event.position().toPoint()
        edge = self._get_resize_edge(pos)
        self._update_cursor_shape(edge)
        super().mouseMoveEvent(event)

    def leaveEvent(self, event):
        """Reset cursor shape when mouse leaves window."""
        self.unsetCursor()
        super().leaveEvent(event)

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            pos = event.position().toPoint()
            edge = self._get_resize_edge(pos)

            if edge:
                if self.windowHandle():
                    self.windowHandle().startSystemResize(edge)
                event.accept()
                return

            if self.header_widget and self.header_widget.geometry().contains(pos):
                if self.windowHandle():
                    self.windowHandle().startSystemMove()
                event.accept()
                return

        super().mousePressEvent(event)

    def eventFilter(self, obj, event):

        if hasattr(self, 'search_widgets') and obj in self.search_widgets:

            if event.type() == QEvent.Type.HoverEnter:
                parentWidget = obj.parentWidget()

                if parentWidget:
                    parentWidget.setProperty("_hover", True)
                    parentWidget.style().unpolish(parentWidget)
                    parentWidget.style().polish(parentWidget)

            elif event.type() == QEvent.Type.HoverLeave:
                parentWidget = obj.parentWidget()

                if parentWidget:
                    parentWidget.setProperty("_hover", False)
                    parentWidget.style().unpolish(parentWidget)
                    parentWidget.style().polish(parentWidget)

        return super().eventFilter(obj, event)


