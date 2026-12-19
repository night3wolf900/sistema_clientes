from django.db import models

class TipoCompra(models.Model):
    nome = models.CharField("Tipo de Compra", max_length=100, unique=True)

    class Meta:
        verbose_name = "Tipo de Compra"
        verbose_name_plural = "Tipos de Compra"

    def __str__(self):
        return self.nome


class Cliente(models.Model):
    nome = models.CharField("Nome completo", max_length=150)
    whatsapp = models.CharField("WhatsApp (com DDD)", max_length=20)
    data_nascimento = models.DateField("Data de nascimento", null=True, blank=True)
    email = models.EmailField("E-mail", blank=True)
    observacoes = models.TextField("Preferências / Observações", blank=True)
    criado_em = models.DateTimeField("Cadastrado em", auto_now_add=True)

    def __str__(self):
        return self.nome


class Compra(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name="compras")
    tipo = models.ForeignKey(TipoCompra, on_delete=models.PROTECT, verbose_name="Tipo de compra")
    valor = models.DecimalField("Valor (R$)", max_digits=10, decimal_places=2)
    data_compra = models.DateField("Data da compra")
    detalhes = models.CharField("Detalhes", max_length=200, blank=True)

    def __str__(self):
        return f"{self.cliente.nome} - {self.tipo.nome} (R$ {self.valor})"


class Promocao(models.Model):
    titulo = models.CharField("Título da promoção", max_length=150)
    mensagem = models.TextField("Texto da oferta (para enviar no WhatsApp)")
    desconto_percentual = models.PositiveIntegerField("Desconto (%)", default=0)
    tipos_alvo = models.ManyToManyField(
        TipoCompra, blank=True, verbose_name="Válida para quem compra"
    )
    data_inicio = models.DateField("Início")
    data_fim = models.DateField("Validade")
    ativa = models.BooleanField("Ativa", default=True)

    class Meta:
        verbose_name = "Promoção"
        verbose_name_plural = "Promoções"

    def __str__(self):
        return f"{self.titulo} ({self.desconto_percentual}% OFF)"