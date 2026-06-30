# Física 2 — Avaliação 3 (Termodinâmica) — Resolução

> Universidade Federal da Grande Dourados — Engenharia Civil
> Prof. Dr. Marcio Roberto Oliveira
> Resolução no estilo: **Dados → Lei/Fórmula → Raciocínio → Substituição → Resultado**, com notas de pegadinhas.

### Constantes usadas

| Grandeza | Valor |
|---|---|
| Pressão atmosférica padrão | $P_{atm} = 1{,}01\times10^{5}\ \mathrm{Pa} = 1{,}00\ \mathrm{atm}$ |
| Calor latente de vaporização da água | $L_V = 2{,}256\times10^{6}\ \mathrm{J/kg}$ |
| Calor específico da água | $c_{\text{água}} = 4186\ \mathrm{J/(kg\cdot K)}$ |
| Constante de Boltzmann | $k_B = 1{,}38\times10^{-23}\ \mathrm{J/K}$ |
| Conversão | $T(\mathrm K) = T(\mathrm{{}^\circ C}) + 273$ |

---

## Problema 1 — Vaporização da água *(2,0 pt)*

**1 litro de água a 100 °C é convertido em vapor a 100 °C, à pressão atmosférica padrão ($1{,}00\ \mathrm{atm} = 1{,}01\times10^{5}\ \mathrm{Pa}$). O volume do vapor após a expansão é $1{,}67\ \mathrm{m^3}$. Determine (a) o trabalho realizado pelo sistema e (b) a variação de energia interna.**

### Dados
- $m = 1\ \mathrm L\ \text{de água} = 1\ \mathrm{kg}$
- $V_i = 1\ \mathrm L = 1{,}0\times10^{-3}\ \mathrm{m^3}$ (líquido);  $V_f = 1{,}67\ \mathrm{m^3}$ (vapor)
- $P = 1{,}01\times10^{5}\ \mathrm{Pa}$ (constante — processo isobárico)
- $T = 100\ \mathrm{{}^\circ C}$ (constante durante a mudança de fase)

### (a) Trabalho realizado pelo sistema
A mudança de fase ocorre à **pressão constante**, então:
$$W = P\,\Delta V = P\,(V_f - V_i)$$

> ⚠️ **Detalhe:** o volume do líquido ($10^{-3}\ \mathrm{m^3}$) é minúsculo perto do vapor ($1{,}67\ \mathrm{m^3}$), mas vamos mantê-lo na conta.

$$W = (1{,}01\times10^{5})(1{,}67 - 1{,}0\times10^{-3}) = (1{,}01\times10^{5})(1{,}669)$$
$$\boxed{W \approx 1{,}69\times10^{5}\ \mathrm J}$$

O trabalho é **positivo**: o sistema (água→vapor) **expande** e realiza trabalho sobre a vizinhança.

### (b) Variação de energia interna
Primeira lei da termodinâmica:
$$\Delta E_{int} = Q - W$$

O calor $Q$ é o necessário para **vaporizar** toda a massa (calor latente):
$$Q = m\,L_V = (1)(2{,}256\times10^{6}) = 2{,}256\times10^{6}\ \mathrm J$$

Logo:
$$\Delta E_{int} = 2{,}256\times10^{6} - 1{,}69\times10^{5}$$
$$\boxed{\Delta E_{int} \approx 2{,}09\times10^{6}\ \mathrm J}$$

> **Interpretação:** das ~2,26 MJ de calor fornecido, só ~0,17 MJ vira trabalho de expansão; o restante (~2,09 MJ) fica armazenado como energia interna (rompimento das ligações intermoleculares do líquido).

---

## Problema 2 — Lei de Distribuição de Velocidades de Maxwell *(2,0 pt)*

$$P(v) = 4\pi\left(\frac{m}{2\pi k_B T}\right)^{3/2} v^2\, e^{-\,mv^2/2k_B T} \tag{1}$$

### (a) Significado e consequências científicas

A função $P(v)$ é uma **densidade de probabilidade**: $P(v)\,dv$ dá a **fração de moléculas** de um gás ideal com velocidade entre $v$ e $v+dv$. Suas principais consequências:

1. **As moléculas NÃO têm todas a mesma velocidade.** Mesmo a uma temperatura fixa existe um *espectro* de velocidades — desde quase paradas até muito rápidas.

2. **A curva é assimétrica** (cauda longa para velocidades altas). Por isso surgem **três velocidades características distintas**, sempre na ordem $v_p < \bar v < v_{rms}$:

$$v_p = \sqrt{\frac{2k_B T}{m}} \quad(\text{mais provável, o pico}); \qquad \bar v = \sqrt{\frac{8k_B T}{\pi m}} \quad(\text{média}); \qquad v_{rms} = \sqrt{\frac{3k_B T}{m}} \quad(\text{média quadrática})$$

3. **Dependência com a temperatura:** quando $T$ aumenta, o pico se **desloca para a direita** (moléculas mais rápidas) e a curva fica **mais larga e mais baixa** — maior dispersão de velocidades. A energia cinética média ($\frac32 k_B T$) cresce com $T$.

4. **Dependência com a massa:** a uma mesma temperatura, gases mais **leves** (menor $m$) têm distribuição deslocada para velocidades maiores. (É por isso que o hidrogênio escapa da atmosfera mais facilmente que o nitrogênio.)

5. **Normalização:** a área total sob a curva é 1 (toda molécula tem *alguma* velocidade): $\int_0^\infty P(v)\,dv = 1$.

6. **Aplicações:** explica taxas de evaporação, velocidade de reações químicas, escape de gases da atmosfera e a base da temperatura como medida da agitação molecular.

### (b) Diagrama da distribuição

![Distribuição de velocidades de Maxwell](assets/maxwell.png)

> **Esquerda:** o efeito da temperatura (curva alarga e desloca para a direita quando $T\uparrow$).
> **Direita:** as três velocidades características, mostrando $v_p < \bar v < v_{rms}$.

---

## Problema 3 — Dilatação de uma esfera de cobre *(2,0 pt)*

**Determine a variação de volume de uma esfera de cobre de raio inicial 5 cm, aquecida de 10 °C para 200 °C. Coeficiente de dilatação linear do cobre: $17\times10^{-6}\ \mathrm{{}^\circ C^{-1}}$.**

### Dados
- $r_0 = 5\ \mathrm{cm} = 0{,}05\ \mathrm m$
- $\Delta T = 200 - 10 = 190\ \mathrm{{}^\circ C}$
- $\alpha_{Cu} = 17\times10^{-6}\ \mathrm{{}^\circ C^{-1}}$

### Lei utilizada — Dilatação volumétrica
$$\Delta V = \beta\,V_0\,\Delta T, \qquad \beta = 3\alpha$$

> **Lembrete:** o volume usa $\beta = 3\alpha$ (cada uma das 3 dimensões dilata com $\alpha$).

### Raciocínio
Volume inicial da esfera:
$$V_0 = \frac{4}{3}\pi r_0^3 = \frac{4}{3}\pi (0{,}05)^3 = 5{,}236\times10^{-4}\ \mathrm{m^3}$$
Coeficiente volumétrico:
$$\beta = 3(17\times10^{-6}) = 51\times10^{-6}\ \mathrm{{}^\circ C^{-1}}$$

### Substituição
$$\Delta V = (51\times10^{-6})(5{,}236\times10^{-4})(190)$$
$$\boxed{\Delta V \approx 5{,}1\times10^{-6}\ \mathrm{m^3} = 5{,}1\ \mathrm{cm^3}}$$

---

## Problema 4 — Aquecedor solar (água × etileno glicol) *(2,0 pt)*

**Eficiência global 20 % (80 % perdido). Intensidade solar $I = 800\ \mathrm{W/m^2}$, aquecer 100 L de 20 °C para 40 °C em 1,0 h. (a) Área para água; (b) Área se a água for substituída por etileno glicol ($\rho = 1{,}11\ \mathrm{kg/L}$, $c = 2400\ \mathrm{J/(kg\cdot{}^\circ C)}$).**

### Dados comuns
- $V = 100\ \mathrm L$;  $\Delta T = 40 - 20 = 20\ \mathrm{{}^\circ C}$
- $t = 1{,}0\ \mathrm h = 3600\ \mathrm s$;  $I = 800\ \mathrm{W/m^2}$;  $\eta = 0{,}20$

### Lei utilizada
$$Q = m\,c\,\Delta T, \qquad \eta = \frac{Q/t}{I\,A} \;\Rightarrow\; A = \frac{Q}{\eta\,I\,t}$$

Denominador comum aos dois itens:
$$\eta\,I\,t = (0{,}20)(800)(3600) = 5{,}76\times10^{5}\ \mathrm J/\mathrm{m^2}$$

### (a) Com água ($m = 100\ \mathrm{kg}$, $c = 4186$)
$$Q_{a} = (100)(4186)(20) = 8{,}372\times10^{6}\ \mathrm J$$
$$A_a = \frac{8{,}372\times10^{6}}{5{,}76\times10^{5}} \;\Rightarrow\; \boxed{A_a \approx 14{,}5\ \mathrm{m^2}}$$

### (b) Com etileno glicol
Massa: $m = \rho V = (1{,}11)(100) = 111\ \mathrm{kg}$.
$$Q_{g} = (111)(2400)(20) = 5{,}328\times10^{6}\ \mathrm J$$
$$A_g = \frac{5{,}328\times10^{6}}{5{,}76\times10^{5}} \;\Rightarrow\; \boxed{A_g \approx 9{,}3\ \mathrm{m^2}}$$

> **Por que o glicol precisa de menos área?** Apesar de mais denso, sua capacidade térmica por litro ($\rho c = 2664\ \mathrm{J/(L\cdot{}^\circ C)}$) é bem menor que a da água ($4186\ \mathrm{J/(L\cdot{}^\circ C)}$) — logo precisa de **menos energia** para o mesmo aquecimento, e a área cai.

---

## Problema 5 — Compressão de oxigênio *(2,0 pt)*

**Cilindro com 10 L de oxigênio a 25 °C e 5 atm. A temperatura sobe para 50 °C e o volume é reduzido para 8 L. (a) Diagrama PV do processo de compressão; (b) pressão final.**

### Dados
- Estado 1: $P_1 = 5\ \mathrm{atm}$, $V_1 = 10\ \mathrm L$, $T_1 = 25\ \mathrm{{}^\circ C} = 298\ \mathrm K$
- Estado 2: $P_2 = ?$, $V_2 = 8\ \mathrm L$, $T_2 = 50\ \mathrm{{}^\circ C} = 323\ \mathrm K$

> ⚠️ **Pegadinha:** as temperaturas **têm que entrar em Kelvin** na lei dos gases.

### (a) Diagrama P–V

![Diagrama PV do processo](assets/diagrama_pv.png)

O gás vai do estado **1** (volume maior, pressão menor) para o estado **2** (volume menor, pressão maior): o volume **diminui** (compressão) e, como ainda aquece, a pressão **sobe** acima da isoterma inicial. Marcam-se os dois estados; o caminho exato entre eles não é único (depende de como o processo é conduzido).

### (b) Pressão final — Lei geral dos gases ideais
$$\frac{P_1 V_1}{T_1} = \frac{P_2 V_2}{T_2} \;\Rightarrow\; P_2 = P_1\,\frac{V_1}{V_2}\,\frac{T_2}{T_1}$$

### Substituição
$$P_2 = 5\cdot\frac{10}{8}\cdot\frac{323}{298} = 5\,(1{,}25)(1{,}0839)$$
$$\boxed{P_2 \approx 6{,}77\ \mathrm{atm} \;\approx\; 6{,}84\times10^{5}\ \mathrm{Pa}}$$

> **Confere o sentido físico:** reduzir o volume (×1,25) **e** aquecer (×1,084) — ambos aumentam a pressão. Por isso $P_2 > P_1$. ✔

---

## Gabarito rápido

| Problema | Resultado |
|---|---|
| 1 (a) Trabalho | $W \approx 1{,}69\times10^{5}\ \mathrm J$ |
| 1 (b) Energia interna | $\Delta E_{int} \approx 2{,}09\times10^{6}\ \mathrm J$ |
| 2 | Conceitual + diagrama ($v_p < \bar v < v_{rms}$) |
| 3 | $\Delta V \approx 5{,}1\ \mathrm{cm^3}$ |
| 4 (a) água | $A_a \approx 14{,}5\ \mathrm{m^2}$ |
| 4 (b) glicol | $A_g \approx 9{,}3\ \mathrm{m^2}$ |
| 5 (b) pressão final | $P_2 \approx 6{,}77\ \mathrm{atm}$ |

**Boa prova! 🚀**
