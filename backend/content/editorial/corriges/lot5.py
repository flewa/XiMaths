CORRIGES = {
    "Inégalité de Chernoff": r"""
Soit $t \in \R$. Comme $\lambda > 0$, la fonction $x \mapsto e^{\lambda x}$ est strictement croissante. On a donc l'égalité d'événements

$$\{X \geq t\} = \{e^{\lambda X} \geq e^{\lambda t}\}.$$

La variable $Y = e^{\lambda X}$ est positive et d'espérance finie, et le réel $a = e^{\lambda t}$ est strictement positif. L'inégalité de Markov donne

$$P(X \geq t) = P(Y \geq a) \leq \frac{E(Y)}{a} = e^{-\lambda t}\, E\left(e^{\lambda X}\right).$$

**Rappel de l'inégalité de Markov.** On a $a\, \mathbf{1}_{\{Y \geq a\}} \leq Y$, car $Y$ est positive. En prenant l'espérance, $a\, P(Y \geq a) \leq E(Y)$.

**Pour s'en servir.** La majoration est vraie pour tous les $\lambda > 0$ permis : on choisit ensuite celui qui la rend la plus petite,

$$P(X \geq t) \leq \inf_{\lambda} \, e^{-\lambda t}\, E\left(e^{\lambda X}\right).$$
""",
}
