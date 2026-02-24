class MainController:

    def __init__(self, view, user):
        self.view = view
        self.user = user

    def init_permissions(self):
        if self.user.role != "admin":
            self.view.disable_report_tab()
