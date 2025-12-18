from export_strategy import make_export_strategy

export_config = {
    "format": "csv",        # csv | json | pdf
    "include_headers": True,
    "compressed": False,
    "destination": "s3",
}

strategy = make_export_strategy(export_config)

strategy.run()
