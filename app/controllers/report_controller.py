from app.services.report_service import ReportService

class ReportController:

    def __init__(self, view):
        self.view = view
        self.service = ReportService()

    def run_report(self, day, month, year):
        if not (day and month and year):
            self.view.show_error("Vui lòng nhập đầy đủ: ngày - tháng - năm!")
            return

        data = self.service.get_daily_report(day, month, year)

        if not data:
            self.view.show_error("Không có dữ liệu trong ngày này!")
        else:
            self.view.render_report(data)
