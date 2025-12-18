from abc import ABC, abstractmethod

class ExportStrategy(ABC):
    """Defines a file export strategy."""

    def __init__(self, config: dict):
        self.export_format = config.get("format")
        self.include_headers = config.get("include_headers", True)
        self.compressed = config.get("compressed", False)
        self.destination = config.get("destination")

    @abstractmethod
    def run(self):
        """Runs the export strategy's shared logic."""
        log_message_parts = [
            "Exporting report as",
            "compressed" if self.compressed else "uncompressed",
            self.export_format.upper(),
            "to",
            self.destination,
        ]

        print(" ".join(log_message_parts))

        # logic continued in extending classes.
        ...


class CsvExportStrategy(ExportStrategy):
    """Defines the CSV export strategy."""
    
    def run(self):
        """Runs the CSV export strategy."""
        super().run()
        print("Successfully exported CSV report!")
        ...


class JsonExportStrategy(ExportStrategy):
    """Defines the JSON export strategy."""

    def run(self):
        """Runs the JSON export strategy."""
        super().run()
        print("Successfully exported JSON report!")
        ...


class PdfExportStrategy(ExportStrategy):
    """Defines the PDF export strategy."""

    def run(self):
        """Runs the PDF export strategy."""
        super().run()
        print("Successfully exported PDF report!")
        ...


def make_export_strategy(config: dict) -> ExportStrategy:
    """Factory function to create ExportStrategy objects from an export configuration."""
    format_map = {
        "csv": CsvExportStrategy,
        "json": JsonExportStrategy,
        "pdf": PdfExportStrategy,
    }
    strategy_class: ExportStrategy = format_map.get(config.get("format").lower())
    if not strategy_class:
        raise ValueError(f"Unsupported export format: {config.get('format')}")
    
    return strategy_class(config)
