import numpy as np
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
import matplotlib.pyplot as plt
import warnings

warnings.filterwarnings('ignore')

class CitadelPortalNetwork:
    def __init__(self, num_nodes=4, num_shots=2048):
        self.num_nodes = num_nodes
        self.num_shots = num_shots
        self.simulator = AerSimulator()

    def create_ghz_portal_network(self):
        qc = QuantumCircuit(self.num_nodes, self.num_nodes, name="GHZ_Citadel_Network")
        qc.h(0)
        for i in range(1, self.num_nodes):
            qc.cx(0, i)

        qc.barrier()
        qc.measure(range(self.num_nodes), range(self.num_nodes))

        t_qc = transpile(qc, self.simulator)
        job = self.simulator.run(t_qc, shots=self.num_shots)
        return job.result().get_counts()

    def create_w_state_portal_network(self):
        qc = QuantumCircuit(self.num_nodes, self.num_nodes, name="W_State_Network")

        qc.ry(2 * np.arccos(1 / np.sqrt(self.num_nodes)), 0)
        qc.ch(0, 1)
        qc.cx(1, 0)
        qc.ch(1, 2)
        qc.cx(2, 1)
        if self.num_nodes > 3:
            qc.ch(2, 3)
            qc.cx(3, 2)

        qc.barrier()
        qc.measure(range(self.num_nodes), range(self.num_nodes))

        # CH kapısı hatasını çözen kritik transpile adımı:
        t_qc = transpile(qc, self.simulator)
        job = self.simulator.run(t_qc, shots=self.num_shots)
        return job.result().get_counts()

    def simulate_portal_routing(self, theta_fluid):
        qc = QuantumCircuit(3, 3)
        qc.h(0)
        qc.ry(theta_fluid, 1)
        qc.cx(0, 1)
        qc.ry(-theta_fluid, 2)
        qc.cx(1, 2)

        qc.measure([0, 1, 2], [0, 1, 2])

        t_qc = transpile(qc, self.simulator)
        job = self.simulator.run(t_qc, shots=self.num_shots)
        return job.result().get_counts()


def visualize_citadel_network(ghz_counts, w_counts, routing_data, fluid_angles):
    fig, axes = plt.subplots(2, 3, figsize=(18, 11))
    fig.suptitle(' RICK SANCHEZ - CITADEL PORTAL NETWORK (ER=EPR V2) ', fontsize=18, fontweight='bold',
                 color='#39ff14', bbox=dict(facecolor='black', alpha=0.9, pad=5))
    fig.patch.set_facecolor('#0f172a')

    for row in axes:
        for ax in row:
            ax.set_facecolor('#1e293b')
            ax.tick_params(colors='white')
            ax.xaxis.label.set_color('white')
            ax.yaxis.label.set_color('white')
            ax.title.set_color('#39ff14')

    # 1. GHZ Network Dağılımı
    ax1 = axes[0, 0]
    states1 = sorted(list(ghz_counts.keys()))
    values1 = [ghz_counts.get(s, 0) for s in states1]
    ax1.bar(states1, values1, color='#ff0055', edgecolor='white', alpha=0.8)
    ax1.set_title('GHZ Citadel Network (Super-Entangled)', fontweight='bold')
    ax1.set_ylabel('Açılma Frekansı')
    ax1.set_xticklabels(states1, rotation=45)

    # 2. W-State Dağılımı
    ax2 = axes[0, 1]
    states2 = sorted(list(w_counts.keys()))
    values2 = [w_counts.get(s, 0) for s in states2]
    ax2.bar(states2, values2, color='#00ccff', edgecolor='white', alpha=0.8)
    ax2.set_title('W-State Network (Single-Traveler Routing)', fontweight='bold')
    ax2.set_xticklabels(states2, rotation=45)

    # 3. Portal Sıvısı Etkisi
    ax3 = axes[0, 2]
    ax3.plot(fluid_angles, routing_data['000'], 'o-', color='#39ff14', linewidth=2, label='C-137 Evreni')
    ax3.plot(fluid_angles, routing_data['111'], 's--', color='#ff00ff', linewidth=2, label='Citadel Merkez')
    ax3.set_title('Portal Fluid Density vs Destination', fontweight='bold')
    ax3.set_xlabel('Sıvı Yoğunluğu (θ Rodyum Parçacığı)')
    ax3.legend(facecolor='#1e293b', labelcolor='white')

    # 4. Ağ Topolojisi Haritası
    ax4 = axes[1, 0]
    ax4.axis('off')
    ax4.set_title('Simulated Wormhole Topology', fontweight='bold')
    ax4.plot([0, 1, 1, 0, 0], [0, 0, 1, 1, 0], 'o-', color='#39ff14', markersize=15, linewidth=3)
    ax4.text(0, 0, 'Portal A', color='white', ha='center', va='bottom', fontweight='bold')
    ax4.text(1, 0, 'Portal B', color='white', ha='center', va='bottom', fontweight='bold')
    ax4.text(1, 1, 'Portal C', color='white', ha='center', va='top', fontweight='bold')
    ax4.text(0, 1, 'Portal D', color='white', ha='center', va='top', fontweight='bold')

    # 5. Enerji Spektrumu
    ax5 = axes[1, 1]
    nodes = [2, 3, 4, 5, 6]
    required_negative_energy = [10 ** 26 * (n ** 2) for n in nodes]
    ax5.plot(nodes, required_negative_energy, 'rX--', markersize=10, linewidth=2)
    ax5.set_yscale('log')
    ax5.set_title('Required Negative Energy per Node', fontweight='bold')
    ax5.set_xlabel('Bağlı Portal Sayısı (Nodes)')
    ax5.set_ylabel('Joule (Logaritmik)')
    ax5.grid(True, which="both", ls="--", color='#475569')

    # 6. Rick'in Teşhis Raporu
    ax6 = axes[1, 2]
    ax6.axis('off')
    summary_text = """
    R.I.C.K. DIAGNOSTIC REPORT
    ==================================
    * Multi-node ER=EPR Link: ACTIVE
    * Fluid Composition: 
      - Dark Matter: 45%
      - Quantum Fluid: 55%
    * Interdimensional Stability: 99.8%

    CRITICAL WARNING:
    Adding the 5th node will require 
    an energy burst equal to 
    a collapsing Microverse Battery!
    ==================================
    "Wubba Lubba Dub Dub! It works!"
    """
    ax6.text(0.05, 0.95, summary_text, transform=ax6.transAxes, fontfamily='monospace',
             fontsize=10, color='#39ff14', verticalalignment='top',
             bbox=dict(boxstyle='round', facecolor='#0f172a', alpha=0.8, edgecolor='#39ff14'))

    plt.tight_layout()
    plt.savefig('citadel_portal_network.png', dpi=150, bbox_inches='tight', facecolor=fig.get_facecolor())
    print("\n Portal ağı şeması başarıyla kaydedildi: citadel_portal_network.png")
    plt.close()


if __name__ == "__main__":
    print(" Rick'in Portal Silahı Çoklu-Evren Simülasyonu Başlatılıyor...")
    network = CitadelPortalNetwork(num_nodes=4)

    ghz_results = network.create_ghz_portal_network()
    w_results = network.create_w_state_portal_network()

    fluid_angles = np.linspace(0, np.pi, 5)
    routing_data = {'000': [], '111': []}
    for angle in fluid_angles:
        res = network.simulate_portal_routing(angle)
        routing_data['000'].append(res.get('000', 0))
        routing_data['111'].append(res.get('111', 0))

    visualize_citadel_network(ghz_results, w_results, routing_data, fluid_angles)