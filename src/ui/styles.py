APP_CSS = """
Screen {
    background: $surface;
}

Header {
    background: $panel;
}

Header HeaderIcon {
    visibility: hidden;
}

#main {
    height: 1fr;
    padding: 1 2;
}

#intro {
    color: $text-muted;
    margin-bottom: 1;
}

#link-input {
    margin-bottom: 1;
}

#queue-title, #downloads-title {
    color: $accent;
    text-style: bold;
    margin: 1 0 0 0;
}

#link-list {
    height: 5;
    margin-bottom: 1;
    border: round $primary;
    background: $panel;
}

#link-list > ListItem {
    padding: 0 1;
}

#actions {
    height: auto;
    margin-bottom: 1;
}

#actions Button {
    margin-right: 1;
}

#downloads {
    height: 1fr;
    padding-top: 1;
    border-top: solid $panel;
}

#downloads-empty {
    color: $text-muted;
}

DownloadProgress {
    height: auto;
    margin-bottom: 1;
    padding: 0 1;
    background: $panel;
}

.download-row {
    height: 1;
}

.download-title {
    width: 1fr;
    text-overflow: ellipsis;
    text-style: bold;
}

.download-info {
    width: auto;
    color: $text-muted;
}

DownloadProgress ProgressBar {
    width: 100%;
    height: 1;
}

OptionsScreen, LogsScreen {
    align: center middle;
    background: $background 60%;
}

#options-dialog, #logs-dialog {
    width: 80%;
    height: 90%;
    padding: 1 2;
    background: $surface;
    border: round $primary;
}

.modal-title {
    color: $accent;
    text-style: bold;
    margin-bottom: 1;
}

#options-body {
    height: 1fr;
    padding-right: 1;
}

.field {
    height: auto;
}

.field-label {
    width: 18;
    height: 1;
    color: $text-muted;
}

.field Input, .field Select {
    width: 1fr;
}

#options-body Checkbox {
    height: auto;
}

.section-title {
    margin-top: 1;
    margin-bottom: 0;
    color: $accent;
    text-style: bold;
}

.modal-actions {
    height: auto;
    margin-top: 1;
    align-horizontal: right;
}

.modal-actions Button {
    margin-left: 1;
}

#log-view {
    height: 1fr;
    background: $panel;
    border: round $panel-lighten-2;
}
"""
