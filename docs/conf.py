project = "DFT Tutorial"
author = ""
html_title = "DFT Tutorial"

extensions = ["myst_parser", "sphinx.ext.mathjax"]
myst_enable_extensions = ["dollarmath", "amsmath", "colon_fence", "tasklist"]
myst_heading_anchors = 3

# 메뉴와 버튼을 영어로 두기 위해 en을 쓴다 (본문은 한국어)
language = "en"
exclude_patterns = ["_build", "_scripts"]

html_theme = "sphinx_rtd_theme"
html_theme_options = {
    "navigation_depth": 2,
    "titles_only": True,  # 왼쪽 메뉴에는 페이지 제목만 보인다
    "collapse_navigation": False,
}
html_static_path = ["_static"]
html_css_files = ["custom.css"]
html_show_sourcelink = False
html_show_copyright = False
