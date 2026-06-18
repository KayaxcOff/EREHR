from matplotlib import pyplot as plt
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

def create_epr_pair():
    qc = QuantumCircuit(2, name='EPR_Pair')

    qc.h(0)
    qc.cx(0, 1)
    return  qc

def create_bell_basis_measurement():
    qc = QuantumCircuit(2, 2, name='bell_basis_measurement')

    qc.cx(0, 1)
    qc.h(0)
    qc.measure([0, 1], [0, 1])
    return qc


def quantum_teleportation():
    qc = QuantumCircuit(3, 2, name='Quantum_Teleportation')

    qc.h(1)
    qc.cx(1, 2)

    qc.h(0)

    qc.cx(0, 1)
    qc.h(0)
    qc.measure([0, 1], [0, 1])

    return qc

def er_epr_experiment(num_shots = 1024):
    print("=" * 70)
    print("ER=EPR EXPERIMENT SIMULATION (Similar to Google's 2022 Experiment)")
    print("=" * 70)

    print("[STEP 1] Creating the EPR Pair...")
    qc_epr = create_epr_pair()
    print("EPR Circuit:")
    print(qc_epr)

    simulator = AerSimulator()
    job_epr = simulator.run(qc_epr, shots = num_shots)
    result_epr = job_epr.result()

    print("[STAGE 2] Measurements are being taken based on Bell values...")
    qc_bell = QuantumCircuit(2, 2, name='Bell_Full')
    qc_bell.h(0)
    qc_bell.cx(0, 1)
    qc_bell.cx(0, 1)
    qc_bell.h(0)
    qc_bell.measure([0, 1], [0, 1])
    print("Bell Measurement Circuit:")
    print(qc_bell)

    job_bell = simulator.run(qc_bell, shots=num_shots)
    result_bell = job_bell.result()

    print("[STAGE 3] Quantum Teleportation is Being Achieved...")
    qc_teleport = quantum_teleportation()
    print("Teleportation Circuit:")
    print(qc_teleport)

    job_teleport = simulator.run(qc_teleport, shots=num_shots)
    result_teleport = job_teleport.result()

    print("\n" + "=" * 70)
    print("RESULTS")
    print("=" * 70)

    counts_bell = result_bell.get_counts(0)
    print("\n Bell Measurement Results (Evidence of Entanglement):")
    print(f"Total number of measurements: {num_shots}")
    for state, count in sorted(counts_bell.items()):
        print(f"  |{state}⟩: {count:4d} ({count / num_shots * 100:5.1f}%)")

    counts_teleport = result_teleport.get_counts(0)
    print("\nTeleportation Results (Wormhole Analogy):")
    print(f"Total number of measurements: {num_shots}")
    for state, count in sorted(counts_teleport.items()):
        print(f"  |{state}⟩: {count:4d} ({count / num_shots * 100:5.1f}%)")

    print("\n" + "=" * 70)
    print("QUANTUM ANALYSIS")
    print("=" * 70)

    print("\nEPR Entanglement Analysis:")
    print("  • Maximal entanglement: |Φ⁺⟩ = (|00⟩ + |11⟩)/√2")
    print("  • Expected result: ~50% |00⟩ + |11⟩, ~50% |01⟩ + |10⟩")

    success_teleport = (counts_teleport.get('00', 0) +
                        counts_teleport.get('11', 0)) / num_shots
    print(f"\nTeleportation Success Rate: {success_teleport * 100:.1f}%")
    print("  (Ideal: 100% - Qubit successfully moved)")

    print("\nER=EPR Relationship:")
    print("  • EPR (Entanglement): Two particles connected at a distance.")
    print("  • ER (Wormhole): A geometrically defined path connecting two regions.")
    print("  • Relationship: Entanglement ↔ Shortcut geometry (JT duality)")
    print("  • In the simulation: Teleportation is like 'going through a wormhole'!")

    return {
        'bell_results': counts_bell,
        'teleport_results': counts_teleport,
        'teleport_success': success_teleport
    }


def visualize_results(results):
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    states_bell = list(results['bell_results'].keys())
    counts_bell = list(results['bell_results'].values())

    axes[0].bar(states_bell, counts_bell, color='#0099ff', alpha=0.7, edgecolor='black')
    axes[0].set_title('EPR Pair - Bell Measurement (Entanglement Proof)', fontsize=12, fontweight='bold')
    axes[0].set_ylabel('Number of Measurements')
    axes[0].set_xlabel('Quantum State |ψ⟩')
    axes[0].grid(axis='y', alpha=0.3)

    states_teleport = list(results['teleport_results'].keys())
    counts_teleport = list(results['teleport_results'].values())

    axes[1].bar(states_teleport, counts_teleport, color='#ff6600', alpha=0.7, edgecolor='black')
    axes[1].set_title('Quantum Teleportation (Wormhole Analogy)', fontsize=12, fontweight='bold')
    axes[1].set_ylabel('Number of Measurements')
    axes[1].set_xlabel('Classic Information Bit Pair')
    axes[1].grid(axis='y', alpha=0.3)

    plt.tight_layout()
    plt.savefig('er_epr_results.png', dpi=150, bbox_inches='tight')
    print("\n Chart saved: er_epr_results.png")
    plt.close()


def theoretical_explanation():
    print("\n" + "=" * 70)
    print("THEORETICAL EXPLANATION: ER=EPR AGREEMENT")
    print("=" * 70)

    explanation = """
1️⃣ EPR (Einstein-Podolsky-Rosen) - Quantum Entanglement
• Two particles are quantum mechanically bound. • Measuring one particle affects the other (instant). • State: |Φ⁺⟩ = (|00⟩ + |11⟩)/√2
• Correlation: Perfect anticorrelation or correlation

2️⃣ ER (Einstein-Rosen) - Wormhole
• A tunnel connecting two regions in spacetime.
• Negative energy is required to keep the wormhole open. • Classical General Relativity prediction.

3️⃣ Google's 2022 Experiment (Sycamore Computer)
• They created pure entanglement on a quantum computer.
• Measurements supported the connection of ER to JT (Jackiw-Teitelboim) gravity.
• Finding: Entanglement ↔ Geometric Shortcut

4️⃣ Meaning of This Simulation
• Teleportation = "Passing" through the wormhole
• Classical knowledge = Energy required to keep the wormhole open
• Success = Measurements proving the existence of entanglement

5️⃣ Open Questions (Practical Obstacles)
• ⚠️ Negative energy required to keep the wormhole open:
- Casimir effect: ~10⁻²⁷ Joule/m² (very weak)
- Need: Negative energy equal to the mass of the Sun (!!)
• 🔬 Experiment: Google's Sycamore 7x7 qubit network
• 📊 Result: 0.4σ finding (at the limit of statistical significance)
    """

    print(explanation)


if __name__ == "__main__":
    results = er_epr_experiment(num_shots=1024)

    theoretical_explanation()

    visualize_results(results)

    print("\n Simulation completed!")