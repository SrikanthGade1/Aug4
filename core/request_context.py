from playwright.sync_api import sync_playwright

def get_request_context(base_url, headers):
    playwright = sync_playwright().start()
    context = playwright.request.new_context(
        base_url=base_url,
        extra_http_headers=headers
    )
    return playwright, context