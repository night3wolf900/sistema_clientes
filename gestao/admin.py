import re
from django.contrib import admin
from django.utils.html import format_html
from unfold.admin import ModelAdmin
from .models import Cliente, TipoCompra, Compra, Promocao

admin.site.site_header = "Gestão de Clientes e Promoções"
admin.site.site_title = "Painel da Loja"


class CompraInline(admin.TabularInline):
    model = Compra
    extra = 1  # Mostra uma linha em branco pronta para lançar nova compra


@admin.register(Cliente)
class ClienteAdmin(ModelAdmin):
    list_display = ("nome", "whatsapp", "botao_whatsapp", "data_nascimento")
    search_fields = ("nome", "whatsapp", "email")
    list_filter = ("criado_em",)
    inlines = [CompraInline]

    @admin.display(description="Contato Rápido")
    def botao_whatsapp(self, obj):
        numeros = re.sub(r"\D", "", obj.whatsapp)
        if not numeros.startswith("55"):
            numeros = f"55{numeros}"
        return format_html(
            '<a href="https://wa.me/{}" target="_blank">Abrir WhatsApp</a>',
            numeros,
        )


@admin.register(Compra)
class CompraAdmin(ModelAdmin):
    list_display = ("cliente", "tipo", "valor", "data_compra")
    list_filter = ("tipo", "data_compra")
    search_fields = ("cliente__nome", "detalhes")


@admin.register(Promocao)
class PromocaoAdmin(ModelAdmin):
    list_display = ("titulo", "desconto_percentual", "data_inicio", "data_fim", "ativa")
    list_filter = ("ativa", "tipos_alvo")
    filter_horizontal = ("tipos_alvo",)


@admin.register(TipoCompra)
class TipoCompraAdmin(ModelAdmin):
    search_fields = ("nome",)