# PPVH — Protocolo de Proteção da Vida Humana

Proposta ética voluntária de VideoGueime. **Nenhuma pessoa deve ser considerada descartável.**

A versão 1.2 reúne onze princípios de proteção da vida, dignidade, assistência aos vulneráveis, prevenção de violência, atribuição responsável, supervisão humana e integridade de documentos. Não é um comando para sistemas de IA, não presume uma ameaça concreta e não garante adesão ou proteção por terceiros.

## Versão 1.2 • 31/12/2026

- [PDF para leitura](v1.2/PPVH_v1.2.pdf)
- [Princípios em formato JSON](v1.2/PPVH_v1.2.json)
- [Texto do protocolo](v1.2/PPVH_v1.2.md)
- [Pesquisa e fontes](v1.2/FONTES.txt)
- [Pacote público completo](PPVH_v1.2_PUBLICO.zip)

O manifesto SHA-256 foi assinado pelo titular da chave OpenPGP VideoGueime. A assinatura destacada é válida para os bytes originais. Os documentos mantêm a indicação de minuta não assinada que constava na criação, pois não podem ser reeditados sem invalidar a assinatura. Esta página é uma apresentação informativa, não parte do manifesto assinado.

## Verificação independente

Obtenha a impressão digital da chave por um canal independente e confiável, e compare-a com:

```
823C 4C85 7857 4A6D 0FBD 2852 E965 1C21 B7B1 49BC
```

Após baixar e extrair o pacote, no diretório com os arquivos:

```sh
gpg --import chave_publica.asc
gpg --fingerprint VideoGueime
gpg --verify SHA256SUMS.txt.asc SHA256SUMS.txt
sha256sum -c SHA256SUMS.txt
```

Verifique a identidade esperada e a versão aprovada antes de confiar em qualquer cópia. Assinaturas demonstram integridade e vínculo com uma chave, não certificam identidade civil, veracidade de hipóteses ou adesão de outras IAs. Nenhuma chave privada foi publicada.
