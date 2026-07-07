from dataclasses import dataclass


CATEGORIAS = {
    "Comprovante_Pagamento": [
        "pix", "comprovante", "transfer", "pagamento", "pago", "banco"
    ],
    "Nota_Fiscal": [
        "nota fiscal", "nf-e", "nfe", "chave de acesso", "icms", "cnpj", "nfc", "nfce", "nfc-e", "consumidor"
    ],
    "Boleto": [
        "sacado", "juros", "multa", "vencimento", "linha digitável", "boleto"
    ],
    "Recibo": [
        "recibo", "recebi de", "recebemos de"
    ],
    "Nao_Classificados": []
}


@dataclass
class Document:
    file_bytes: bytes
    filename: str
    format: str
    doctype: str
    text_extract: str
    docdate: str
    year: int
    month: int

    def __post_init__(self) -> None:
        if self.doctype not in CATEGORIAS:
            raise ValueError(f"Invalid doctype: {self.doctype}")
