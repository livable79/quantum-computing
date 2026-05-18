import time
import psutil
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

def run_stress_test(max_qubits=40):
    simulator = AerSimulator(method='statevector')
    print("🚀 Starting Quantum Simulation Stress Test...")
    print("--------------------------------------------------")
    print(f"{'Qubits':<8}{'States to Track':<18}{'Time (Seconds)':<18}{'RAM Usage':<12}")
    print("--------------------------------------------------")

    for qubits in range(2, max_qubits + 1):
        # 1. Calculate how many states your CPU has to track
        num_states = 2**qubits
        
        # 2. Build a circuit that puts ALL qubits into superposition
        qc = QuantumCircuit(qubits)
        qc.h(range(qubits))
        qc.measure_all()
        
        # 3. Track RAM and Time before the simulation
        start_time = time.time()
        
        try:
            # 4. Run the simulation
            # We set shots=1 because we just want to see if the CPU can compute the statevector
            job = simulator.run(qc, shots=1)
            result = job.result()
            
            # 5. Calculate elapsed time and current system RAM usage
            elapsed_time = time.time() - start_time
            ram_percent = psutil.virtual_memory().percent
            
            print(f"{qubits:<8}{num_states:<18,}{elapsed_time:<18.4f}{ram_percent}%")
            
            # Safety break: If a single step takes more than 15 seconds, stop the test
            if elapsed_time > 15.0:
                print(f"\n🛑 Test stopped: Simulation time exceeded 15 seconds at {qubits} qubits.")
                break
                
        except MemoryError:
            print(f"\n💥 CRASH: Out of Memory at {qubits} qubits! Your laptop cannot hold {num_states:,} states in RAM.")
            break
        except Exception as e:
            print(f"\n❌ Simulator halted at {qubits} qubits due to hardware limits: {e}")
            break

# Run the test
run_stress_test()
