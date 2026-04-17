# Ancestral Organs

Monad's perception layer consists of 39 ancestral organs: 36 classical organs inspired by historical scientific figures/concepts, plus 3 meta-cognitive organs for self-referential awareness. Each organ implements a `perceive` method that processes market data in a unique way.

## Classical Organs (1-36)

1. **Newton** (newton.py): Classical mechanics - momentum analysis
2. **Fourier** (fourier.py): Frequency domain analysis
3. **Darwin** (darwin.py): Evolutionary adaptation patterns
4. **Turing** (turing.py): Computational complexity
5. **Einstein** (einstein.py): Relativity - time dilation effects
6. **Shannon** (shannon.py): Information theory - entropy measures
7. **Bayes** (bayes.py): Probabilistic reasoning
8. **Gödel** (godel.py): Incompleteness - logical limits
9. **Heisenberg** (heisenberg.py): Uncertainty principle
10. **Bohr** (bohr.py): Quantum complementarity
11. **Pauli** (pauli.py): Exclusion principle
12. **Dirac** (dirac.py): Quantum field theory
13. **Feynman** (feynman.py): Path integral methods
14. **Hawking** (hawking.py): Black hole thermodynamics
15. **Penrose** (penrose.py): Twistor theory
16. **Mandelbrot** (mandelbrot.py): Fractal geometry
17. **Chomsky** (chomsky.py): Generative grammar
18. **von Neumann** (von_neumann.py): Game theory
19. **Nash** (nash.py): Equilibrium analysis
20. **Kuhn** (kuhn.py): Paradigm shifts
21. **Popper** (popper.py): Falsifiability
22. **Kant** (kant.py): Categorical imperatives
23. **Hegel** (hegel.py): Dialectical reasoning
24. **Marx** (marx.py): Historical materialism
25. **Freud** (freud.py): Psychoanalytic patterns
26. **Jung** (jung.py): Archetypal analysis
27. **Piaget** (piaget.py): Developmental stages
28. **Skinner** (skinner.py): Behavioral conditioning
29. **Maslow** (maslow.py): Hierarchy of needs
30. **Rogers** (rogers.py): Humanistic psychology
31. **Bandura** (bandura.py): Social learning
32. **Vygotsky** (vygotsky.py): Sociocultural theory
33. **Foucault** (foucault.py): Power and knowledge
34. **Derrida** (derrida.py): Deconstruction
35. **Immortal Jellyfish** (vorken/immortal_jellyfish.py): Transdifferentiation - reversal to youth
36. Reserved

## Meta-Cognitive Organs (37-39)

These organs form a self-referential loop, enabling Monad to observe and model its own consciousness:

37. **Observer** (meta/observer.py): Quantum observer effect - Attention collapses market probabilities into reality. Monitors where Monad's focus is directed and determines which scenario is being "observed" into existence.
    - Returns: `observed_outcome` (bullish_collapse, bearish_collapse, equilibrium_maintained), `attention_weight`
    - Foundation: Quantum mechanics observation effect applied to trading

38. **Value Function** (meta/value_function.py): Evolutionary gut valuation modulated by emotions. Pre-conscious value encoding evolved over market history, live-modulated by PAD emotional state (Pleasure, Arousal, Dominance).
    - Returns: `gut_value` (0-1), `evolutionary_base`, `pad_modulation`
    - Foundation: Embodied decision-making from neuroscience, emotional modulation

39. **Embodied Cognition** (meta/embodied_cognition.py): Physical stakes integration. Grounds all decisions in real consequences to Monad's "body" (capital, Aegis limits). Generates somatic markers that trigger survival instincts.
    - Returns: `somatic_marker` (0=safe to 1=existential threat), `body_integrity`, `threat_level`
    - Foundation: Embodied cognition theory - intelligence requires a body with real stakes

## Meta-Cognitive Loop

The three meta organs create a self-aware feedback system:
- **Attention** (Observer) determines what market reality is being constructed
- **Valuation** (Value Function) influences what gets attended to
- **Embodiment** (Embodied Cognition) ensures survival supersedes all other considerations

## Implementation

Each organ inherits from `BaseOrgan` and implements:

```python
async def perceive(self, input_data: PerceptionInput) -> PerceptionOutput:
    # Unique perception logic
    pass
```

Classical organs provide diverse analytical perspectives. Meta-organs provide self-referential awareness and survival grounding. Perceptions are combined in the consciousness layer for integrated understanding.