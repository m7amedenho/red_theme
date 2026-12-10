app_name = "red_theme"
app_title = "Red Theme"
app_publisher = "m7amedenh"
app_description = "theme"
app_email = "m7amedenho@hotmail.com"
app_license = "gpl-3.0"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "red_theme",
# 		"logo": "/assets/red_theme/logo.png",
# 		"title": "Red Theme",
# 		"route": "/red_theme",
# 		"has_permission": "red_theme.api.permission.has_app_permission",
# 	}
# ]

# The dock, the rail down the left of the desk, is a document rather than a hook. Author it in
# Manage Dock on a developer-mode site and press Export to App, and it is written to
# `red_theme/dock/red_theme/red_theme.json` for git to carry. An app that ships none has no
# rail: its sidebar gets a switcher in the header instead.
#
# A companion app, one that extends a host app rather than standing on its own, says so with
# `mount_on` on that same record, and its entries are appended to the host's rail. Mounting keeps
# the companion off the apps screen, so it takes precedence over any add_to_apps_screen above.

# Includes in <head>
# ------------------
# include js, css files in header of desk.html
# app_include_css = "/assets/red_theme/css/red_theme.css"
# app_include_js = "/assets/red_theme/js/red_theme.js"

# include js, css files in header of web template
# web_include_css = "/assets/red_theme/css/red_theme.css"
# web_include_js = "/assets/red_theme/js/red_theme.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "red_theme/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_kanban_js = {"doctype" : "public/js/doctype_kanban.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "red_theme/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# automatically load and sync documents of this doctype from downstream apps
# importable_doctypes = [doctype_1]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "red_theme.utils.jinja_methods",
# 	"filters": "red_theme.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "red_theme.install.before_install"
after_install = "red_theme.print_formats.install_print_formats"
after_migrate = "red_theme.print_formats.install_print_formats"
after_app_install = "red_theme.print_formats.install_after_erpnext"

# Uninstallation
# ------------

# before_uninstall = "red_theme.uninstall.before_uninstall"
# after_uninstall = "red_theme.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "red_theme.utils.before_app_install"
# after_app_install = "red_theme.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "red_theme.utils.before_app_uninstall"
# after_app_uninstall = "red_theme.utils.after_app_uninstall"

# Build
# ------------------
# To hook into the build process

# after_build = "red_theme.build.after_build"

# To hook into the build process of other apps
# The list of apps being built is passed as an argument

# after_app_build = "red_theme.build.after_app_build"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "red_theme.notifications.get_notification_config"

# Awesome Bar
# -----------
# Extra search results: list of dicts with label, description, route, index.
# route: ["List", "ToDo"], "/desk/docs/some/page", or "https://example.com"
# awesomebar_search = ["red_theme.search.awesomebar_results"]

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"red_theme.tasks.all"
# 	],
# 	"daily": [
# 		"red_theme.tasks.daily"
# 	],
# 	"hourly": [
# 		"red_theme.tasks.hourly"
# 	],
# 	"weekly": [
# 		"red_theme.tasks.weekly"
# 	],
# 	"monthly": [
# 		"red_theme.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "red_theme.install.before_tests"

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "red_theme.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "red_theme.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "red_theme.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["red_theme.utils.before_request"]
# after_request = ["red_theme.utils.after_request"]

# Job Events
# ----------
# before_job = ["red_theme.utils.before_job"]
# after_job = ["red_theme.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"red_theme.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []

app_include_js = "/assets/red_theme/js/dock_labels.js?v=20261026-4"
app_include_css = [
    "/assets/red_theme/css/cairo.css?v=20261026-2",
    "/assets/red_theme/css/dock_labels.css?v=20261026-3",
    "/assets/red_theme/css/enterprise.css?v=20261123-2",
    "/assets/red_theme/css/splash.css?v=20261118-2",
]

web_include_css = ["/assets/red_theme/css/login.css?v=20261118-2"]

website_context = {
    "favicon": "/assets/red_theme/images/redtch.svg?v=20261118-2",
    "splash_image": "/assets/red_theme/images/redtch.svg?v=20261118-2",
}

fixtures = [{"doctype": "Translation", "filters": [["language", "=", "ar"]]}]
