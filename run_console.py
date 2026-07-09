from phantom_core.modules.loader_dummy import boot_sequence
from phantom_core.modules.telemetry_forge import forge_report
from phantom_core.modules.beacon_shadow import fake_beacon_loop
from phantom_core.modules.memory_noise import build_noise_map
from phantom_core.modules.cipher_ghost import ghost_mix

def banner():
    print("""
██████╗ ██╗  ██╗ █████╗ ███╗   ██╗████████╗ ██████╗ ███╗   ███╗
██╔══██╗██║  ██║██╔══██╗████╗  ██║╚══██╔══╝██╔═══██╗████╗ ████║
██████╔╝███████║███████║██╔██╗ ██║   ██║   ██║   ██║██╔████╔██║
██╔═══╝ ██╔══██║██╔══██║██║╚██╗██║   ██║   ██║   ██║██║╚██╔╝██║
██║     ██║  ██║██║  ██║██║ ╚████║   ██║   ╚██████╔╝██║ ╚═╝ ██║
╚═╝     ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝   ╚═╝    ╚═════╝ ╚═╝     ╚═╝
                 O P S   L A B   /   S I M U L A T I O N
""")

def main():
    banner()
    boot_sequence()
    print("[phase:noise] building fake memory map...")
    noise = build_noise_map(12)
    print("[phase:cipher] mixing dummy payload string...")
    mixed = ghost_mix("THIS_IS_A_DUMMY_STRING_NOT_A_PAYLOAD")
    print("[phase:telemetry] forging mock report...")
    report = forge_report(noise, mixed)
    print("[phase:beacon] running fake beacon loop...")
    fake_beacon_loop(rounds=6)
    print("[report]")
    for key, value in report.items():
        print(f"  {key}: {value}")
    print("[done] simulation complete. no real system activity performed.")

if __name__ == "__main__":
    main()
