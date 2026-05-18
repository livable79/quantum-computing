import time
import psutil
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

def run_mps_test(max_qubits=60):
    # CHANGED: We tell the simulator to use the Matrix Product State method
    simulator = AerSimulator(method='matrix_product_state')
    
    print("🚀 Starting Quantum MPS Simulation Test...")
    print("--------------------------------------------------")
    print(f"{'Qubits':<8}{'States to Track':<18}{'Time (Seconds)':<18}{'RAM Usage':<12}")
    print("--------------------------------------------------")

    for qubits in range(2, max_qubits + 1, 5): # Increments by 5 qubits to save time
        num_states = 2**qubits
        
        # Build a linear circuit layout that MPS handles incredibly well
        qc = QuantumCircuit(qubits)
        for i in range(qubits):
            qc.h(i)
        qc.measure_all()
        
        start_time = time.time()
        
        try:
            job = simulator.run(qc, shots=1)
            result = job.result()
            
            elapsed_time = time.time() - start_time
            ram_percent = psutil.virtual_memory().percent
            
            print(f"{qubits:<8}{num_states:<18,}{elapsed_time:<18.4f}{ram_percent}%")
            
            if elapsed_time > 15.0:
                print(f"\n🛑 Stopped: Simulation time exceeded 15 seconds at {qubits} qubits.")
                break
                
        except MemoryError:
            print(f"\n💥 CRASH: Out of Memory at {qubits} qubits!")
            break
        except Exception as e:
            print(f"\n❌ Halted at {qubits} qubits: {e}")
            break

run_mps_test()
