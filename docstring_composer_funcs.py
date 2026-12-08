"""مولّد تلقائياً — مكتبة docstring_composer لـ APL.

مكتبة docstring_composer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية docstring_composer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DOCSTRING_COMPOSER_FUNCS = {
    "دوكسترينج_كومبوسير_دس_ستشيما_دوكسترينج_ستشيما_دوك_بارام": "docstring_composer.ds_schema.docstring_schema.DocParam",
    "دوكسترينج_كومبوسير_دس_ستشيما_دوكسترينج_ستشيما_دوك_ريتورن": "docstring_composer.ds_schema.docstring_schema.DocReturn",
    "دوكسترينج_كومبوسير_دس_ستشيما_دوكسترينج_ستشيما_دوك_ريس": "docstring_composer.ds_schema.docstring_schema.DocRaise",
    "دوكسترينج_كومبوسير_دس_ستشيما_دوكسترينج_ستشيما_دوك_يكسامبل": "docstring_composer.ds_schema.docstring_schema.DocExample",
    "دوكسترينج_كومبوسير_دس_ستشيما_دوكسترينج_ستشيما_دوكسترينج_ستشيما": "docstring_composer.ds_schema.docstring_schema.DocstringSchema",
    "دوكسترينج_كومبوسير_دس_ستشيما_دوكسترينج_ستشيما_دوكسترينج_ستشيما_كومبوس": "docstring_composer.ds_schema.docstring_schema.DocstringSchema.compose",
    "دوكسترينج_كومبوسير_دس_ستشيما_دوكسترينج_ستشيما_فيري_هيغ_كومبليكسيتي_دوكسترينج_ستشيما": "docstring_composer.ds_schema.docstring_schema.VeryHighComplexityDocstringSchema",
    "دوكسترينج_كومبوسير_دس_ستشيما_دوكسترينج_ستشيما_لو_كومبليكسيتي_دوكسترينج_ستشيما": "docstring_composer.ds_schema.docstring_schema.LowComplexityDocstringSchema",
    "دوكسترينج_كومبوسير_دس_ستشيما_دوكسترينج_ستشيما_ميديوم_كومبليكسيتي_دوكسترينج_ستشيما": "docstring_composer.ds_schema.docstring_schema.MediumComplexityDocstringSchema",
    "دوكسترينج_كومبوسير_دس_ستشيما_دوكسترينج_ستشيما_هيغ_كومبليكسيتي_دوكسترينج_ستشيما": "docstring_composer.ds_schema.docstring_schema.HighComplexityDocstringSchema",
    "دوكسترينج_كومبوسير_ستشيما_حمّل_ستشيما": "docstring_composer.schema.load_schema",
    "دوكسترينج_كومبوسير_فورماتيرس_أساس_فورماتير": "docstring_composer.formatters.BaseFormatter",
    "دوكسترينج_كومبوسير_فورماتيرس_أساس_فورماتير_فورمات": "docstring_composer.formatters.BaseFormatter.format",
    "دوكسترينج_كومبوسير_فورماتيرس_بيثون_جوجل_بيثون_جوجل_فورماتير": "docstring_composer.formatters.python_google.PythonGoogleFormatter",
    "دوكسترينج_كومبوسير_فورماتيرس_بيثون_جوجل_بيثون_جوجل_فورماتير_فورمات": "docstring_composer.formatters.python_google.PythonGoogleFormatter.format",
    "دوكسترينج_كومبوسير_فورماتيرس_بيثون_ريست_بيثون_ري_ST_فورماتير": "docstring_composer.formatters.python_rest.PythonReSTFormatter",
    "دوكسترينج_كومبوسير_فورماتيرس_بيثون_ريست_بيثون_ري_ST_فورماتير_فورمات": "docstring_composer.formatters.python_rest.PythonReSTFormatter.format",
    "دوكسترينج_كومبوسير_فورماتيرس_بيثون_سفينكس_بيثون_سفينكس_فورماتير": "docstring_composer.formatters.python_sphinx.PythonSphinxFormatter",
    "دوكسترينج_كومبوسير_فورماتيرس_بيثون_سفينكس_بيثون_سفينكس_فورماتير_فورمات": "docstring_composer.formatters.python_sphinx.PythonSphinxFormatter.format",
    "دوكسترينج_كومبوسير_فورماتيرس_بيثون_نومبي_بيثون_نومبي_فورماتير": "docstring_composer.formatters.python_numpy.PythonNumpyFormatter",
    "دوكسترينج_كومبوسير_فورماتيرس_بيثون_نومبي_بيثون_نومبي_فورماتير_فورمات": "docstring_composer.formatters.python_numpy.PythonNumpyFormatter.format",
    "دوكسترينج_كومبوسير_فورماتيرس_بيثون_يبيدوك_بيثون_يبيدوك_فورماتير": "docstring_composer.formatters.python_epydoc.PythonEpydocFormatter",
    "دوكسترينج_كومبوسير_فورماتيرس_بيثون_يبيدوك_بيثون_يبيدوك_فورماتير_فورمات": "docstring_composer.formatters.python_epydoc.PythonEpydocFormatter.format",
    "دوكسترينج_كومبوسير_فورماتيرس_جافا_جافادوك_جافا_جافادوك_فورماتير": "docstring_composer.formatters.java_javadoc.JavaJavadocFormatter",
    "دوكسترينج_كومبوسير_فورماتيرس_جافا_جافادوك_جافا_جافادوك_فورماتير_فورمات": "docstring_composer.formatters.java_javadoc.JavaJavadocFormatter.format",
    "دوكسترينج_كومبوسير_فورماتيرس_جس_جسدوك_جس_جسدوك_فورماتير": "docstring_composer.formatters.js_jsdoc.JsJsdocFormatter",
    "دوكسترينج_كومبوسير_فورماتيرس_جس_جسدوك_جس_جسدوك_فورماتير_فورمات": "docstring_composer.formatters.js_jsdoc.JsJsdocFormatter.format",
    "دوكسترينج_كومبوسير_فورماتيرس_جلب_فورماتير": "docstring_composer.formatters.get_formatter",
    "دوكسترينج_كومبوسير_فورماتيرس_جو_جودوك_جو_جو_دوك_فورماتير": "docstring_composer.formatters.go_godoc.GoGoDocFormatter",
    "دوكسترينج_كومبوسير_فورماتيرس_جو_جودوك_جو_جو_دوك_فورماتير_فورمات": "docstring_composer.formatters.go_godoc.GoGoDocFormatter.format",
    "دوكسترينج_كومبوسير_فورماتيرس_روبي_يارد_روبي_يارد_فورماتير": "docstring_composer.formatters.ruby_yard.RubyYardFormatter",
    "دوكسترينج_كومبوسير_فورماتيرس_روبي_يارد_روبي_يارد_فورماتير_فورمات": "docstring_composer.formatters.ruby_yard.RubyYardFormatter.format",
    "دوكسترينج_كومبوسير_فورماتيرس_ريجيستير_فورماتير": "docstring_composer.formatters.register_formatter",
    "دوكسترينج_كومبوسير_فورماتيرس_فب_فبدوك_فب_فب_دوك_فورماتير": "docstring_composer.formatters.php_phpdoc.PhpPhpDocFormatter",
    "دوكسترينج_كومبوسير_فورماتيرس_فب_فبدوك_فب_فب_دوك_فورماتير_فورمات": "docstring_composer.formatters.php_phpdoc.PhpPhpDocFormatter.format",
    "دوكسترينج_كومبوسير_فورماتيرس_قائمة_سوبورتيد_فورماتس": "docstring_composer.formatters.list_supported_formats",
    "دوكسترينج_كومبوسير_فورماتيرس_ك_دوكسيجين_C_دوكسيجين_فورماتير": "docstring_composer.formatters.c_doxygen.CDoxygenFormatter",
    "دوكسترينج_كومبوسير_فورماتيرس_ك_دوكسيجين_C_دوكسيجين_فورماتير_فورمات": "docstring_composer.formatters.c_doxygen.CDoxygenFormatter.format",
    "دوكسترينج_كومبوسير_فورماتيرس_كب_دوكسيجين_كب_دوكسيجين_فورماتير": "docstring_composer.formatters.cpp_doxygen.CppDoxygenFormatter",
    "دوكسترينج_كومبوسير_فورماتيرس_كب_دوكسيجين_كب_دوكسيجين_فورماتير_فورمات": "docstring_composer.formatters.cpp_doxygen.CppDoxygenFormatter.format",
    "دوكسترينج_كومبوسير_فورماتيرس_كشارب_كسملدوك_C_شارب_كسمل_دوك_فورماتير": "docstring_composer.formatters.csharp_xmldoc.CSharpXmlDocFormatter",
    "دوكسترينج_كومبوسير_فورماتيرس_كشارب_كسملدوك_C_شارب_كسمل_دوك_فورماتير_فورمات": "docstring_composer.formatters.csharp_xmldoc.CSharpXmlDocFormatter.format",
    "دوكسترينج_كومبوسير_فورماتيرس_كوتلين_كدوك_كوتلين_K_دوك_فورماتير": "docstring_composer.formatters.kotlin_kdoc.KotlinKDocFormatter",
    "دوكسترينج_كومبوسير_فورماتيرس_كوتلين_كدوك_كوتلين_K_دوك_فورماتير_فورمات": "docstring_composer.formatters.kotlin_kdoc.KotlinKDocFormatter.format",
    "دوكسترينج_كومبوسير_كلي_مين": "docstring_composer.cli.main",
    "دوكسترينج_كومبوسير_كومبوسير_دوكسترينج_كومبوسير": "docstring_composer.composer.DocstringComposer",
    "دوكسترينج_كومبوسير_كومبوسير_دوكسترينج_كومبوسير_كونفيرت": "docstring_composer.composer.DocstringComposer.convert",
    "دوكسترينج_كومبوسير_وتيلس_نص_يندينت_أسطر": "docstring_composer.utils.text.indent_lines",
}

DOCSTRING_COMPOSER_CONSTS = {
}

IMPORT_MODULES = ['docstring_composer', 'docstring_composer.cli', 'docstring_composer.composer', 'docstring_composer.ds_schema.docstring_schema', 'docstring_composer.formatters', 'docstring_composer.formatters.c_doxygen', 'docstring_composer.formatters.cpp_doxygen', 'docstring_composer.formatters.csharp_xmldoc', 'docstring_composer.formatters.go_godoc', 'docstring_composer.formatters.java_javadoc', 'docstring_composer.formatters.js_jsdoc', 'docstring_composer.formatters.kotlin_kdoc', 'docstring_composer.formatters.php_phpdoc', 'docstring_composer.formatters.python_epydoc', 'docstring_composer.formatters.python_google', 'docstring_composer.formatters.python_numpy', 'docstring_composer.formatters.python_rest', 'docstring_composer.formatters.python_sphinx', 'docstring_composer.formatters.ruby_yard', 'docstring_composer.schema', 'docstring_composer.utils.text']
IMPORT_CHECK = r"(?<![\w.])(?:docstring_composer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DOCSTRING_COMPOSER_HELP = [
    "# docstring_composer - مكتبة docstring_composer للغة APL",
]

_DOCSTRING_COMPOSER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _docstring_composer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DOCSTRING_COMPOSER_CONSTS:
        return DOCSTRING_COMPOSER_CONSTS[word]
    if word in DOCSTRING_COMPOSER_FUNCS:
        return DOCSTRING_COMPOSER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DOCSTRING_COMPOSER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DOCSTRING_COMPOSER_TOKEN.sub(_docstring_composer_replace, text)
