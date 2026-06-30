# Física 2 — Resolução das Listas 7, 8 e 9 (Conteúdo da P3)

> Prof. Dr. Marcio Roberto Oliveira — UFGD
> Resolução organizada no estilo: **Dados → Lei/Fórmula → Raciocínio → Manipulação algébrica → Substituição → Resultado**, com notas sobre pegadinhas e erros comuns.

---

## Constantes e dados padrão usados

| Grandeza | Símbolo | Valor |
|---|---|---|
| Constante dos gases | $R$ | $8{,}31\ \mathrm{J/(mol\cdot K)}$ |
| Constante de Boltzmann | $k$ | $1{,}38\times10^{-23}\ \mathrm{J/K}$ |
| Número de Avogadro | $N_A$ | $6{,}02\times10^{23}\ \mathrm{mol^{-1}}$ |
| Constante de Stefan–Boltzmann | $\sigma$ | $5{,}67\times10^{-8}\ \mathrm{W/(m^2\cdot K^4)}$ |
| Calor específico da água | $c_{\text{água}}$ | $4186\ \mathrm{J/(kg\cdot K)}$ |
| Pressão atmosférica | $P_{atm}$ | $1{,}01\times10^{5}\ \mathrm{Pa}$ |
| Coef. dilatação linear — alumínio | $\alpha_{Al}$ | $23\times10^{-6}\ \mathrm{{}^\circ C^{-1}}$ |
| Calor específico da prata | $c_{Ag}$ | $236\ \mathrm{J/(kg\cdot K)}$ |
| Calor latente de fusão da prata | $L_{F,Ag}$ | $105\times10^{3}\ \mathrm{J/kg}$ |
| Ponto de fusão da prata | $T_{f,Ag}$ | $\approx 962\ \mathrm{{}^\circ C}\ (1235\ \mathrm K)$ |

> **Conversão fundamental:** $T(\mathrm K) = T(\mathrm{{}^\circ C}) + 273$. Para **variações** vale $\Delta T(\mathrm K) = \Delta T(\mathrm{{}^\circ C})$.

---

# LISTA 7 — Temperatura e Calor

---

## Exercício 1 — Dilatação de uma esfera de alumínio

**Determine a variação de volume de uma esfera de alumínio com raio inicial de 10 cm, aquecida de 0,0 °C para 100 °C.**

### Dados
- $r_0 = 10\ \mathrm{cm} = 0{,}10\ \mathrm m$
- $\Delta T = 100 - 0 = 100\ \mathrm{{}^\circ C}$
- $\alpha_{Al} = 23\times10^{-6}\ \mathrm{{}^\circ C^{-1}}$

### Lei utilizada — Dilatação volumétrica
$$\Delta V = \beta\, V_0\, \Delta T, \qquad \text{com } \beta = 3\alpha$$

> **Por quê $\beta = 3\alpha$?** Volume $\propto L^3$. Como cada dimensão dilata com $\alpha$, o volume dilata com $3\alpha$ (em primeira ordem).

### Raciocínio
Primeiro o volume inicial da esfera:
$$V_0 = \frac{4}{3}\pi r_0^3 = \frac{4}{3}\pi (0{,}10)^3 = 4{,}189\times10^{-3}\ \mathrm{m^3}$$

Coeficiente volumétrico:
$$\beta = 3\alpha = 3\,(23\times10^{-6}) = 69\times10^{-6}\ \mathrm{{}^\circ C^{-1}}$$

### Substituição
$$\Delta V = (69\times10^{-6})(4{,}189\times10^{-3})(100)$$
$$\boxed{\Delta V \approx 2{,}9\times10^{-5}\ \mathrm{m^3} \;=\; 29\ \mathrm{cm^3}}$$

---

## Exercício 2 — Moeda de cobre aquecida (variações percentuais)

**Ao aumentar a temperatura de uma moeda de cobre em 100 °C, o diâmetro aumenta 0,18 %. Determine o aumento percentual de (a) área, (b) espessura, (c) volume, (d) massa específica; e (e) o coeficiente de dilatação linear.**

### Dados
- $\dfrac{\Delta L}{L} = 0{,}18\% = 0{,}0018$  (dilatação **linear** do diâmetro)
- $\Delta T = 100\ \mathrm{{}^\circ C}$

### Lei utilizada — Relações entre dilatações
Para pequenas variações, derivando $A\propto L^2$ e $V\propto L^3$:
$$\frac{\Delta L}{L}=\alpha\,\Delta T,\qquad \frac{\Delta A}{A}\approx 2\frac{\Delta L}{L},\qquad \frac{\Delta V}{V}\approx 3\frac{\Delta L}{L}$$

### Raciocínio e resultados

**(a) Área** — toda dimensão de área cresce com o dobro da linear:
$$\frac{\Delta A}{A} = 2(0{,}18\%) = \boxed{0{,}36\%}$$

**(b) Espessura** — é uma dimensão **linear**, logo dilata igual ao diâmetro:
$$\frac{\Delta e}{e} = \alpha\,\Delta T = \boxed{0{,}18\%}$$

**(c) Volume** — o triplo da linear:
$$\frac{\Delta V}{V} = 3(0{,}18\%) = \boxed{0{,}54\%}$$

**(d) Massa específica** $\rho = m/V$. A massa **não muda** ao aquecer, mas o volume aumenta, então $\rho$ **diminui**:
$$\frac{\Delta\rho}{\rho} \approx -\frac{\Delta V}{V} = \boxed{-0{,}54\%}$$

> ⚠️ **Pegadinha:** a densidade **cai**, por isso o sinal negativo. É o único item negativo.

**(e) Coeficiente de dilatação linear**:
$$\alpha = \frac{\Delta L/L}{\Delta T} = \frac{0{,}0018}{100} = \boxed{1{,}8\times10^{-5}\ \mathrm{{}^\circ C^{-1}}}$$

---

## Exercício 3 — Energia para fundir prata

**Calcule a menor quantidade de energia (em joules) para fundir 30 g de prata inicialmente a 15,0 °C.**

### Dados
- $m = 30\ \mathrm g = 0{,}030\ \mathrm{kg}$
- $T_i = 15\ \mathrm{{}^\circ C}$; ponto de fusão $T_f = 962\ \mathrm{{}^\circ C}$
- $c_{Ag} = 236\ \mathrm{J/(kg\cdot K)}$; $L_{F} = 105\times10^{3}\ \mathrm{J/kg}$

### Lei utilizada — Calor sensível + calor latente
$$Q = \underbrace{m\,c\,\Delta T}_{\text{aquecer até fundir}} + \underbrace{m\,L_F}_{\text{fundir (muda de fase)}}$$

> **Raciocínio:** "fundir" exige dois passos: **(1)** levar a prata de 15 °C até a temperatura de fusão (962 °C), e **(2)** pagar o calor latente para a mudança sólido→líquido. "Menor quantidade" = só o necessário, sem superaquecer.

### Substituição
Aquecimento ($\Delta T = 962 - 15 = 947\ \mathrm{{}^\circ C}$):
$$Q_1 = (0{,}030)(236)(947) = 6{,}70\times10^{3}\ \mathrm J$$

Fusão:
$$Q_2 = (0{,}030)(105\times10^{3}) = 3{,}15\times10^{3}\ \mathrm J$$

Total:
$$Q = 6704 + 3150 \;\Rightarrow\; \boxed{Q \approx 9{,}9\times10^{3}\ \mathrm J \approx 9{,}9\ \mathrm{kJ}}$$

---

## Exercício 4 — Aquecedor solar (área do coletor)

**Eficiência global 20 %. Qual área de coleta aquece 200 L de água de 20 °C para 40 °C em 1,0 h, com intensidade solar de 700 W/m²?**

### Dados
- $V = 200\ \mathrm L \Rightarrow m = 200\ \mathrm{kg}$ (água: $1\ \mathrm L = 1\ \mathrm{kg}$)
- $\Delta T = 40 - 20 = 20\ \mathrm{{}^\circ C}$;  $c = 4186\ \mathrm{J/(kg\cdot K)}$
- $t = 1{,}0\ \mathrm h = 3600\ \mathrm s$;  $I = 700\ \mathrm{W/m^2}$;  $\eta = 0{,}20$

### Leis utilizadas
$$Q = m\,c\,\Delta T, \qquad P_{\text{útil}} = \frac{Q}{t}, \qquad \eta = \frac{P_{\text{útil}}}{P_{\text{incidente}}}, \qquad P_{\text{incidente}} = I\cdot A$$

### Raciocínio
A área entra na potência **incidente**. Como só 20 % vira calor útil, a luz que precisa chegar é maior que a potência útil. Isolando a área:
$$A = \frac{P_{\text{incidente}}}{I} = \frac{P_{\text{útil}}/\eta}{I} = \frac{Q}{\eta\,I\,t}$$

### Substituição
$$Q = (200)(4186)(20) = 1{,}674\times10^{7}\ \mathrm J$$
$$A = \frac{1{,}674\times10^{7}}{(0{,}20)(700)(3600)} = \frac{1{,}674\times10^{7}}{5{,}04\times10^{5}}$$
$$\boxed{A \approx 33\ \mathrm{m^2}}$$

---

## Exercício 5 — Aquecedor de imersão (tempo)

**Aquecedor de 200 W aquece 100 g de água de 23 °C para 100 °C. Calcule o tempo, desprezando perdas.**

### Dados
- $P = 200\ \mathrm W$;  $m = 0{,}100\ \mathrm{kg}$;  $\Delta T = 100 - 23 = 77\ \mathrm{{}^\circ C}$;  $c = 4186\ \mathrm{J/(kg\cdot K)}$

### Leis utilizadas
$$Q = m\,c\,\Delta T, \qquad P = \frac{Q}{t}\;\Rightarrow\; t = \frac{Q}{P}$$

### Substituição
$$Q = (0{,}100)(4186)(77) = 3{,}22\times10^{4}\ \mathrm J$$
$$t = \frac{3{,}22\times10^{4}}{200} \;\Rightarrow\; \boxed{t \approx 161\ \mathrm s \approx 2{,}7\ \mathrm{min}}$$

---

## Exercício 6 — Calor específico e calor específico molar

**Substância com massa molar 50,0 g/mol. Adicionando 314 J a 30,0 g, a temperatura sobe de 25,0 °C para 45,0 °C. Determine (a) o calor específico, (b) o calor específico molar e (c) o número de mols.**

### Dados
- $M = 50{,}0\ \mathrm{g/mol} = 0{,}0500\ \mathrm{kg/mol}$;  $Q = 314\ \mathrm J$
- $m = 30{,}0\ \mathrm g = 0{,}0300\ \mathrm{kg}$;  $\Delta T = 45 - 25 = 20{,}0\ \mathrm{{}^\circ C}$

### Leis utilizadas
$$Q = m\,c\,\Delta T \qquad ; \qquad Q = n\,C\,\Delta T \qquad ; \qquad n = \frac{m}{M}$$

### Resolução

**(c) Mols** (faço primeiro, ajuda em (b)):
$$n = \frac{m}{M} = \frac{30{,}0}{50{,}0} = \boxed{0{,}600\ \mathrm{mol}}$$

**(a) Calor específico:**
$$c = \frac{Q}{m\,\Delta T} = \frac{314}{(0{,}0300)(20{,}0)} = \frac{314}{0{,}600} \;\Rightarrow\; \boxed{c \approx 523\ \mathrm{J/(kg\cdot K)}}$$

**(b) Calor específico molar:**
$$C = \frac{Q}{n\,\Delta T} = \frac{314}{(0{,}600)(20{,}0)} = \frac{314}{12{,}0} \;\Rightarrow\; \boxed{C \approx 26{,}2\ \mathrm{J/(mol\cdot K)}}$$

> **Confere:** $C = c\cdot M = 523 \times 0{,}0500 \approx 26{,}2\ \mathrm{J/(mol\cdot K)}$. ✔

---

## Exercício 7 — Radiação térmica de uma esfera (Stefan–Boltzmann)

**Esfera de raio 0,500 m, emissividade 0,850, a 27,0 °C, em ambiente a 77,0 °C. Qual a taxa com que a esfera (a) emite e (b) absorve radiação? (c) Qual a taxa líquida de troca de energia?**

### Dados
- $r = 0{,}500\ \mathrm m$;  $\varepsilon = 0{,}850$;  $\sigma = 5{,}67\times10^{-8}\ \mathrm{W/(m^2 K^4)}$
- $T_{esf} = 27\ \mathrm{{}^\circ C} = 300\ \mathrm K$;  $T_{amb} = 77\ \mathrm{{}^\circ C} = 350\ \mathrm K$

> ⚠️ **Pegadinha clássica:** na lei de Stefan–Boltzmann a temperatura **TEM que estar em Kelvin** (entra elevada à 4ª potência).

### Lei utilizada — Lei de Stefan–Boltzmann
$$P = \sigma\,\varepsilon\,A\,T^4, \qquad A = 4\pi r^2$$

### Raciocínio
Área da esfera:
$$A = 4\pi(0{,}500)^2 = \pi \approx 3{,}1416\ \mathrm{m^2}$$
Fator comum: $\sigma\varepsilon A = (5{,}67\times10^{-8})(0{,}850)(3{,}1416) = 1{,}514\times10^{-7}\ \mathrm{W/K^4}$

**(a) Emite** (usa a temperatura da esfera):
$$P_{emit} = \sigma\varepsilon A\,T_{esf}^4 = (1{,}514\times10^{-7})(300)^4 \;\Rightarrow\; \boxed{P_{emit} \approx 1{,}23\times10^{3}\ \mathrm W}$$

**(b) Absorve** (usa a temperatura do ambiente):
$$P_{abs} = \sigma\varepsilon A\,T_{amb}^4 = (1{,}514\times10^{-7})(350)^4 \;\Rightarrow\; \boxed{P_{abs} \approx 2{,}27\times10^{3}\ \mathrm W}$$

**(c) Taxa líquida:**
$$P_{liq} = P_{abs} - P_{emit} = 2272 - 1226 \;\Rightarrow\; \boxed{P_{liq} \approx +1{,}05\times10^{3}\ \mathrm W}$$

> **Interpretação:** o ambiente é mais quente que a esfera, então o saldo é **positivo (ganho)** — a esfera está se aquecendo.

---

## Exercício 8 — Perda de energia no espaço sideral (estimativa)

**Exposto ao espaço sideral (longe do Sol, sem traje), você irradia muito mais do que absorve. (a) Com que taxa você perderia energia? (b) Quanta energia em 30 s? Use emissividade 0,90 e estime os demais dados.**

### Dados (estimativas razoáveis)
- $\varepsilon = 0{,}90$
- Área da pele: $A \approx 1{,}8\ \mathrm{m^2}$ (adulto médio)
- Temperatura da pele: $T_{pele} \approx 33\ \mathrm{{}^\circ C} = 306\ \mathrm K$
- Temperatura do espaço: $T_{amb} \approx 0\ \mathrm K$ (o fundo cósmico, ~2,7 K, é desprezível)

### Lei utilizada — Stefan–Boltzmann (saldo líquido)
$$P_{liq} = \sigma\,\varepsilon\,A\,\big(T_{pele}^4 - T_{amb}^4\big) \approx \sigma\,\varepsilon\,A\,T_{pele}^4$$

### Substituição

**(a)** 
$$P = (5{,}67\times10^{-8})(0{,}90)(1{,}8)(306)^4 \;\Rightarrow\; \boxed{P \approx 8\times10^{2}\ \mathrm W \approx 800\ \mathrm W}$$

**(b)** Energia em 30 s:
$$E = P\cdot t = (800)(30) \;\Rightarrow\; \boxed{E \approx 2{,}4\times10^{4}\ \mathrm J}$$

> **Observação:** os valores dependem das estimativas (área da pele e temperatura). Com $A=2\ \mathrm{m^2}$ e $T=310\ \mathrm K$ chega-se a $\approx 9{,}4\times10^2$ W e $\approx 2{,}8\times10^4$ J. A **ordem de grandeza (~centenas de watts)** é o que importa.

---

# LISTA 8 — Teoria Cinética dos Gases (TCG)

---

## Exercício 1 — Mols e átomos de ouro

**Ouro tem massa molar 197 g/mol. (a) Quantos mols há em 2,50 g? (b) Quantos átomos?**

### Dados
- $M = 197\ \mathrm{g/mol}$;  $m = 2{,}50\ \mathrm g$;  $N_A = 6{,}02\times10^{23}\ \mathrm{mol^{-1}}$

### Leis utilizadas
$$n = \frac{m}{M}, \qquad N = n\,N_A$$

### Substituição

**(a)** 
$$n = \frac{2{,}50}{197} \;\Rightarrow\; \boxed{n \approx 1{,}27\times10^{-2}\ \mathrm{mol}}$$

**(b)** 
$$N = (1{,}27\times10^{-2})(6{,}02\times10^{23}) \;\Rightarrow\; \boxed{N \approx 7{,}64\times10^{21}\ \text{átomos}}$$

---

## Exercício 2 — Densidade de moléculas no melhor vácuo

**O melhor vácuo de laboratório tem $P \approx 1{,}01\times10^{-13}$ Pa. Quantas moléculas há por cm³ a 293 K?**

### Dados
- $P = 1{,}01\times10^{-13}\ \mathrm{Pa}$;  $T = 293\ \mathrm K$;  $k = 1{,}38\times10^{-23}\ \mathrm{J/K}$

### Lei utilizada — Gás ideal na forma de $N$ moléculas
$$PV = N\,k\,T \;\Rightarrow\; \frac{N}{V} = \frac{P}{k\,T}$$

### Substituição
$$\frac{N}{V} = \frac{1{,}01\times10^{-13}}{(1{,}38\times10^{-23})(293)} = \frac{1{,}01\times10^{-13}}{4{,}04\times10^{-21}} = 2{,}50\times10^{7}\ \mathrm{moléculas/m^3}$$

Convertendo para cm³ ($1\ \mathrm{m^3} = 10^{6}\ \mathrm{cm^3}$):
$$\frac{N}{V} = \frac{2{,}50\times10^{7}}{10^{6}} \;\Rightarrow\; \boxed{\frac{N}{V} \approx 25\ \mathrm{moléculas/cm^3}}$$

> Mesmo no "melhor vácuo", ainda há ~25 moléculas em cada cm³!

---

## Exercício 3 — Pneu de automóvel (lei geral dos gases)

**Pneu: $V_1 = 1{,}64\times10^{-2}\ \mathrm{m^3}$, pressão manométrica 165 kPa a 15,0 °C. Qual a pressão manométrica quando $T_2 = 30{,}0$ °C e $V_2 = 1{,}67\times10^{-2}\ \mathrm{m^3}$? Use $P_{atm} = 1{,}01\times10^{5}$ Pa.**

### Dados
- $P_{1,man} = 165\ \mathrm{kPa}$;  $T_1 = 15\ \mathrm{{}^\circ C} = 288\ \mathrm K$;  $V_1 = 1{,}64\times10^{-2}\ \mathrm{m^3}$
- $T_2 = 30\ \mathrm{{}^\circ C} = 303\ \mathrm K$;  $V_2 = 1{,}67\times10^{-2}\ \mathrm{m^3}$
- $P_{atm} = 1{,}01\times10^{5}\ \mathrm{Pa} = 101\ \mathrm{kPa}$

> ⚠️ **Ponto-chave:** a lei dos gases usa pressão **absoluta**, não manométrica. Então convertemos: $P_{abs} = P_{man} + P_{atm}$, resolvemos, e no fim voltamos para manométrica.

### Lei utilizada — Lei geral dos gases ideais
$$\frac{P_1 V_1}{T_1} = \frac{P_2 V_2}{T_2} \;\Rightarrow\; P_2 = P_1\,\frac{V_1}{V_2}\,\frac{T_2}{T_1}$$

### Raciocínio
Pressão absoluta inicial:
$$P_{1,abs} = 165 + 101 = 266\ \mathrm{kPa} = 2{,}66\times10^{5}\ \mathrm{Pa}$$

### Substituição
$$P_{2,abs} = (2{,}66\times10^{5})\left(\frac{1{,}64\times10^{-2}}{1{,}67\times10^{-2}}\right)\left(\frac{303}{288}\right)$$
$$P_{2,abs} = (2{,}66\times10^{5})(0{,}9820)(1{,}0521) = 2{,}75\times10^{5}\ \mathrm{Pa}$$

Voltando para manométrica:
$$P_{2,man} = P_{2,abs} - P_{atm} = 2{,}75\times10^{5} - 1{,}01\times10^{5}$$
$$\boxed{P_{2,man} \approx 1{,}74\times10^{5}\ \mathrm{Pa} \approx 174\ \mathrm{kPa}}$$

---

## Exercício 4 — Energia cinética de translação do nitrogênio

**Qual a energia cinética de translação das moléculas de nitrogênio a 1600 K?**

### Dados
- $T = 1600\ \mathrm K$;  $k = 1{,}38\times10^{-23}\ \mathrm{J/K}$

### Lei utilizada — Energia cinética média (translação)
$$\overline{K} = \frac{3}{2}\,k\,T$$

> **Note:** a energia cinética média **só depende da temperatura**, não importa o gás (poderia ser O₂, He...). O fato de ser nitrogênio é irrelevante para o resultado.

### Substituição
$$\overline{K} = \frac{3}{2}(1{,}38\times10^{-23})(1600) \;\Rightarrow\; \boxed{\overline{K} \approx 3{,}31\times10^{-20}\ \mathrm J}$$

---

## Exercício 5 — Velocidade média e média quadrática

**Velocidades de 10 moléculas: 2,0; 3,0; 4,0; ...; 11 km/s. Determine (a) a velocidade média e (b) a velocidade média quadrática (rms).**

### Dados
- Velocidades (km/s): $2,3,4,5,6,7,8,9,10,11$;  $N = 10$

### Leis utilizadas
$$v_{m} = \frac{\sum v_i}{N}, \qquad v_{rms} = \sqrt{\frac{\sum v_i^2}{N}}$$

### Resolução

**(a) Velocidade média:**
$$\sum v_i = 2+3+\dots+11 = 65 \;\Rightarrow\; v_m = \frac{65}{10} = \boxed{6{,}5\ \mathrm{km/s}}$$

**(b) Velocidade média quadrática:**
$$\sum v_i^2 = 4+9+16+25+36+49+64+81+100+121 = 505$$
$$v_{rms} = \sqrt{\frac{505}{10}} = \sqrt{50{,}5} \;\Rightarrow\; \boxed{v_{rms} \approx 7{,}1\ \mathrm{km/s}}$$

> **Sempre $v_{rms} > v_m$** — a média quadrática "pesa" mais as velocidades altas. Isso vale para qualquer distribuição.

---

## Exercício 6 — Energia interna de gás monoatômico

**Qual a energia interna de 1,0 mol de gás ideal monoatômico a 273 K?**

### Dados
- $n = 1{,}0\ \mathrm{mol}$;  $T = 273\ \mathrm K$;  $R = 8{,}31\ \mathrm{J/(mol\cdot K)}$

### Lei utilizada — Energia interna (monoatômico, 3 graus de liberdade)
$$E_{int} = \frac{3}{2}\,n\,R\,T$$

### Substituição
$$E_{int} = \frac{3}{2}(1{,}0)(8{,}31)(273) \;\Rightarrow\; \boxed{E_{int} \approx 3{,}40\times10^{3}\ \mathrm J}$$

---

## Exercício 7 — Compressão isobárica (1ª lei da termodinâmica)

**Gás ideal inicialmente a 300 K é comprimido à pressão constante de 25 N/m² de 3,0 m³ para 1,8 m³. No processo, 75 J são perdidos como calor. (a) Qual a variação de energia interna? (b) Qual a temperatura final?**

### Dados
- $T_1 = 300\ \mathrm K$;  $P = 25\ \mathrm{N/m^2}$ (constante)
- $V_1 = 3{,}0\ \mathrm{m^3}$;  $V_2 = 1{,}8\ \mathrm{m^3}$
- Calor: $Q = -75\ \mathrm J$ (perdido → **negativo**)

### Leis utilizadas
$$W = P\,\Delta V \quad(\text{trabalho realizado PELO gás}), \qquad \Delta E_{int} = Q - W \quad(\text{1ª lei})$$

> ⚠️ **Convenção de sinais:** aqui $W$ é o trabalho **feito pelo gás**. Em compressão o gás é comprimido → $W < 0$. Calor perdido → $Q < 0$.

### Resolução

**(a)** Trabalho:
$$W = P\,\Delta V = (25)(1{,}8 - 3{,}0) = (25)(-1{,}2) = -30\ \mathrm J$$
Primeira lei:
$$\Delta E_{int} = Q - W = (-75) - (-30) = -75 + 30 \;\Rightarrow\; \boxed{\Delta E_{int} = -45\ \mathrm J}$$

**(b)** À pressão constante, $\dfrac{V}{T} = \text{const}$ (Lei de Charles/Gay-Lussac):
$$\frac{V_1}{T_1} = \frac{V_2}{T_2} \;\Rightarrow\; T_2 = T_1\,\frac{V_2}{V_1} = 300\cdot\frac{1{,}8}{3{,}0} \;\Rightarrow\; \boxed{T_2 = 180\ \mathrm K}$$

---

## Exercício 8 — Energia interna independe da trajetória

**Duas trajetórias de $i$ até $f$ (ver diagrama PV). A trajetória 1 tem: expansão isotérmica ($|W|=50$ J), expansão adiabática ($|W|=40$ J), compressão isotérmica ($|W|=30$ J) e compressão adiabática ($|W|=25$ J). Qual a variação de energia interna do gás indo de $i$ a $f$ pela trajetória 2?**

### Conceito-chave
$E_{int}$ é uma **função de estado**: depende apenas dos pontos inicial e final, **não da trajetória**. Logo:
$$\Delta E_{int}^{(\text{traj. 2})} = \Delta E_{int}^{(\text{traj. 1})}$$
Basta somar as variações de energia interna de cada etapa da trajetória 1.

### Leis por tipo de processo
- **Isotérmico:** $\Delta T = 0 \Rightarrow \Delta E_{int} = 0$.
- **Adiabático:** $Q = 0 \Rightarrow \Delta E_{int} = -W$ (pela 1ª lei $\Delta E_{int}=Q-W$).
- **Sinal do trabalho:** expansão → $W>0$; compressão → $W<0$.

### Tabela das etapas (trajetória 1)

| Etapa | Processo | $W$ (J) | $\Delta E_{int} = Q - W$ |
|---|---|---|---|
| 1 | Expansão isotérmica | $+50$ | $0$ |
| 2 | Expansão adiabática | $+40$ | $-40$ |
| 3 | Compressão isotérmica | $-30$ | $0$ |
| 4 | Compressão adiabática | $-25$ | $+25$ |

### Soma
$$\Delta E_{int} = 0 + (-40) + 0 + (+25) \;\Rightarrow\; \boxed{\Delta E_{int} = -15\ \mathrm J}$$

> Como é função de estado, **pela trajetória 2 a variação é a mesma: $-15$ J.**

---

# LISTA 9 — Máquinas Térmicas

---

## Exercício 1 — Calor numa expansão isotérmica reversível (entropia)

**Quanta energia deve ser transferida como calor numa expansão isotérmica reversível de um gás ideal a 132 °C, se a entropia aumenta 46,0 J/K?**

### Dados
- $T = 132\ \mathrm{{}^\circ C} = 405\ \mathrm K$;  $\Delta S = 46{,}0\ \mathrm{J/K}$

### Lei utilizada — Variação de entropia (processo isotérmico reversível)
$$\Delta S = \frac{Q}{T} \;\Rightarrow\; Q = T\,\Delta S$$

> ⚠️ Temperatura **em Kelvin** na entropia, sempre.

### Substituição
$$Q = (405)(46{,}0) \;\Rightarrow\; \boxed{Q \approx 1{,}86\times10^{4}\ \mathrm J \approx 18{,}6\ \mathrm{kJ}}$$

---

## Exercício 2 — Máquina de Carnot (eficiência e trabalho)

**Máquina de Carnot opera entre 235 °C e 115 °C, absorvendo $6{,}3\times10^{4}$ J por ciclo na temperatura mais alta. (a) Eficiência? (b) Trabalho por ciclo?**

### Dados
- $T_H = 235\ \mathrm{{}^\circ C} = 508\ \mathrm K$;  $T_C = 115\ \mathrm{{}^\circ C} = 388\ \mathrm K$
- $Q_H = 6{,}3\times10^{4}\ \mathrm J$

### Leis utilizadas — Carnot
$$\varepsilon_C = 1 - \frac{T_C}{T_H} \qquad ; \qquad W = \varepsilon\,Q_H$$

> ⚠️ Na eficiência de Carnot, **temperaturas em Kelvin** (é uma razão de temperaturas absolutas).

### Resolução

**(a) Eficiência:**
$$\varepsilon_C = 1 - \frac{388}{508} = 1 - 0{,}7638 \;\Rightarrow\; \boxed{\varepsilon_C \approx 0{,}236 = 23{,}6\%}$$

**(b) Trabalho por ciclo:**
$$W = \varepsilon\,Q_H = (0{,}236)(6{,}3\times10^{4}) \;\Rightarrow\; \boxed{W \approx 1{,}49\times10^{4}\ \mathrm J}$$

---

## Exercício 3 — Motor de automóvel (ganhos e perdas de calor)

**Eficiência de um motor é 25 % realizando 8,2 kJ de trabalho por ciclo. (a) Energia $Q_{ganho}$ por ciclo? (b) Energia $Q_{perdida}$ por ciclo? Depois, se a eficiência sobe para 31 % (mesmo trabalho por ciclo), quais os novos valores?**

### Dados
- $\varepsilon_1 = 0{,}25$;  $W = 8{,}2\ \mathrm{kJ}$;  $\varepsilon_2 = 0{,}31$

### Leis utilizadas
$$\varepsilon = \frac{W}{Q_{ganho}} \;\Rightarrow\; Q_{ganho} = \frac{W}{\varepsilon}, \qquad Q_{perdida} = Q_{ganho} - W$$

### Resolução — eficiência 25 %

**(a)** 
$$Q_{ganho} = \frac{8{,}2}{0{,}25} \;\Rightarrow\; \boxed{Q_{ganho} = 32{,}8\ \mathrm{kJ}}$$

**(b)** 
$$Q_{perdida} = 32{,}8 - 8{,}2 \;\Rightarrow\; \boxed{Q_{perdida} = 24{,}6\ \mathrm{kJ}}$$

### Resolução — eficiência 31 % (mesmo $W = 8{,}2$ kJ)
$$Q_{ganho}' = \frac{8{,}2}{0{,}31} \;\Rightarrow\; \boxed{Q_{ganho}' \approx 26{,}5\ \mathrm{kJ}}$$
$$Q_{perdida}' = 26{,}5 - 8{,}2 \;\Rightarrow\; \boxed{Q_{perdida}' \approx 18{,}3\ \mathrm{kJ}}$$

> **Interpretação:** mais eficiente = queima menos combustível ($Q_{ganho}$ cai de 32,8 → 26,5 kJ) e desperdiça menos calor ($Q_{perdida}$ cai de 24,6 → 18,3 kJ) para o **mesmo** trabalho útil.

---

## Exercício 4 — Refrigerador de Carnot (coeficiente de desempenho)

**Refrigerador de Carnot extrai 35,0 kJ como calor por ciclo, com coeficiente de desempenho 4,60. (a) Energia transferida ao ambiente por ciclo? (b) Trabalho por ciclo?**

### Dados
- $Q_C = 35{,}0\ \mathrm{kJ}$ (calor extraído da fonte fria);  $K = 4{,}60$ (coef. de desempenho)

### Leis utilizadas
$$K = \frac{Q_C}{W} \;\Rightarrow\; W = \frac{Q_C}{K}, \qquad Q_H = Q_C + W \ \ (\text{conservação de energia})$$

> **Raciocínio:** num refrigerador, o trabalho do compressor "empurra" o calor da fonte fria para a quente. Tudo que entra (calor extraído + trabalho) é jogado no ambiente: $Q_H = Q_C + W$.

### Resolução

**(b) Trabalho por ciclo** (faço primeiro):
$$W = \frac{Q_C}{K} = \frac{35{,}0}{4{,}60} \;\Rightarrow\; \boxed{W \approx 7{,}61\ \mathrm{kJ}}$$

**(a) Energia entregue ao ambiente:**
$$Q_H = Q_C + W = 35{,}0 + 7{,}61 \;\Rightarrow\; \boxed{Q_H \approx 42{,}6\ \mathrm{kJ}}$$

---

## Exercício 5 — Potência de um motor Otto (2 tempos)

**Motor Otto monocilíndrico de 2 tempos, razão de compressão $r = 10$. Trabalho líquido por ciclo $W = 500$ J. Opera a 4800 rpm. Calcule a potência.**

### Dados
- $W = 500\ \mathrm J$ por ciclo;  rotação $= 4800\ \mathrm{rpm}$
- **2 tempos** → **1 ciclo de potência por volta** do virabrequim
- $r = 10$ → *não é necessário* para a potência (já temos $W$ direto)

### Lei utilizada
$$P = W \cdot f \qquad (f = \text{ciclos por segundo})$$

> ⚠️ **Pegadinha (2 tempos × 4 tempos):**
> - **2 tempos:** 1 ciclo a cada **1** volta → $f = \dfrac{\mathrm{rpm}}{60}$.
> - **4 tempos:** 1 ciclo a cada **2** voltas → $f = \dfrac{\mathrm{rpm}}{120}$.
>
> A razão de compressão $r = 10$ é uma informação **distratora** aqui (serviria para calcular a eficiência, não a potência).

### Raciocínio
Frequência de ciclos (2 tempos):
$$f = \frac{4800\ \mathrm{rpm}}{60} = 80\ \mathrm{ciclos/s}$$

### Substituição
$$P = W\,f = (500)(80) \;\Rightarrow\; \boxed{P = 4{,}0\times10^{4}\ \mathrm W = 40\ \mathrm{kW} \approx 54\ \mathrm{cv}}$$

---

## Resumo rápido de fórmulas (cola de revisão)

**Temperatura e Calor (Lista 7)**
- Dilatação: $\Delta L = \alpha L_0\Delta T$ · $\Delta A = 2\alpha A_0\Delta T$ · $\Delta V = 3\alpha V_0\Delta T$
- Calor sensível: $Q = mc\Delta T$ · Calor latente: $Q = mL$
- Potência: $P = Q/t$ · Eficiência: $\eta = P_{útil}/P_{incidente}$
- Radiação: $P = \sigma\varepsilon A T^4$ (T em **K**) · líquida: $P = \sigma\varepsilon A(T^4 - T_{amb}^4)$

**Teoria Cinética dos Gases (Lista 8)**
- $n = m/M$ · $N = nN_A$
- Gás ideal: $PV = nRT = NkT$ · geral: $P_1V_1/T_1 = P_2V_2/T_2$
- Energia cinética média: $\overline K = \tfrac32 kT$ · $v_{rms}=\sqrt{\overline{v^2}}$
- Energia interna (monoatômico): $E_{int} = \tfrac32 nRT$
- 1ª lei: $\Delta E_{int} = Q - W$, com $W = P\Delta V$ (isobárico)

**Máquinas Térmicas (Lista 9)**
- Entropia (isot. rev.): $\Delta S = Q/T$
- Eficiência: $\varepsilon = W/Q_H = 1 - Q_C/Q_H$ · Carnot: $\varepsilon_C = 1 - T_C/T_H$ (T em **K**)
- Refrigerador: $K = Q_C/W$ · $Q_H = Q_C + W$
- Potência: $P = W\cdot f$ (2 tempos: $f=\mathrm{rpm}/60$; 4 tempos: $f=\mathrm{rpm}/120$)

> **Dicas de prova:** (1) sempre cheque se a fórmula pede **Kelvin** (radiação, Carnot, entropia, gás ideal). (2) Convenção de sinais da 1ª lei: $Q$ entra (+), sai (−); $W$ expansão (+), compressão (−). (3) $E_{int}$ e $S$ são **funções de estado** (independem do caminho).

**Bons estudos e boa prova! 🚀**
