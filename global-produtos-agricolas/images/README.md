# Fotos a tirar — Global Produtos Agrícolas

Nenhuma foto entrou na página ainda. As duas que existem no Google (fachada com
fiação atravessando na frente e pátio lateral) têm resolução baixa demais para
qualquer slot grande — servem só como referência de cor.

Enquanto as fotos não chegam, cada slot mostra uma composição geométrica com a
especificação escrita dentro. No `index.html`, cada slot tem um comentário
`<!-- SUBSTITUIR: ... -->` com o markup `<picture>` pronto para colar.

## Lista

| Arquivo | Tamanho | O que enquadrar |
|---|---|---|
| `hero.jpg` | 2400×1350 (`@2x` 3200×1800, `hero-mobile.jpg` 1200×900) | Fachada em fim de tarde, luz lateral. **Sem a fiação atravessando na frente e sem carro na frente da placa.** |
| `historia.jpg` | 1600px de largura (`@2x` 3200px) | Interior com prateleira cheia, corredor em perspectiva, luz de dia entrando pela porta. |
| `galeria-1.jpg` | 1400×1400 (1:1) | Balcão em atendimento — vendedor e produtor conversando. |
| `galeria-2.jpg` | 1400×1400 (1:1) | Caminhão da frota carregado no pátio, placa da loja ao fundo. |
| `galeria-3.jpg` | 1400×1400 (1:1) | Descarga na fazenda ou agrônomo no talhão. |
| `galeria-4.jpg` | 1400×1400 (1:1) | Equipe na frente da loja, todos juntos, luz do fim da tarde. |
| `og-global.jpg` | 1200×630 | Placa da fachada, nome legível — é a imagem que aparece ao compartilhar o link. |
| `logo-global.svg` | vetor | Logotipo oficial em curvas. Hoje o lockup está reconstruído em SVG dentro do HTML. |
| `logo-marca-1..8.svg` | altura 120px, fundo transparente | Logos das marcas representadas. |

## Como exportar

Gerar cada foto em três formatos, mesmo nome e extensões diferentes —
o `<picture>` já está escrito para AVIF → WebP → JPG:

```
historia.avif   historia.webp   historia.jpg
historia@2x.avif historia@2x.webp historia@2x.jpg
```

Orçamento de peso: hero ≤ 350 KB, página inteira ≤ 1,8 MB. O público abre no
celular, muitas vezes em 4G ruim.

## Tratamento

Não editar foto por foto. Todas recebem o mesmo tratamento pela classe `.foto`
no CSS: `saturate(1.05) contrast(1.06) brightness(.98)`, camada `#1B3E7E` em
`multiply` a 22% e grão por cima. A galeria usa `.duo` — duotone azul/verde no
repouso e cor real no hover.
