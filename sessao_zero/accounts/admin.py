# O admin.site.register() padrão do Django só funciona com models do
# django.db.models (banco relacional). Como Usuario é um Document do
# MongoEngine, ele não aparece automaticamente no /admin/.
#
# O pacote "django-mongoengine" tem um ModelAdmin compatível, caso seja
# preciso ver ou editar usuários pelo admin. Por enquanto, o endpoint
# /status/mongo/ (core/views.py) já serve para conferir rapidamente o que
# está salvo no banco durante o desenvolvimento.
