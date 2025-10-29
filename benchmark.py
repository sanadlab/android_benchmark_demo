import os
import subprocess
import sys


TEST_RUNNER="androidx.benchmark.junit4.AndroidBenchmarkRunner"

CMD="adb shell am instrument -w -m -e androidx.benchmark.suppressErrors \"EMULATOR,LOW-BATTERY\" -e -e debug false -e class 'com.example.cryptobenchmark.{test_class}' {test_package}/{test_runner}"

def run_command(command, text=True):
    """Executes a shell command and returns its output."""
    try:
        result = subprocess.run(
            command,
            check=True,
            capture_output=True,
            text=text,
            shell=True # Use shell=True to allow command chaining if needed, but be cautious
        )
        return result.stdout.strip()
    except FileNotFoundError:
        print(f"Error: Command '{command.split()[0]}' not found.")
        print("Please ensure 'adb' is installed and in your system's PATH.")
        sys.exit(1)
    except subprocess.CalledProcessError as e:
        print(f"Error executing command: {''.join(e.cmd)}")
        print(f"Return code: {e.returncode}")
        print(f"Output:\n{e.stdout.strip()}")
        print(f"Error Output:\n{e.stderr.strip()}")
        sys.exit(1)


def build_exec_cmd(test_class="com.sanad.benchmark.ExampleNonJetpackFibBenchmarkTests",test_package="com.sanad.benchmark.test"):
    return CMD.format(test_class=test_class, 
    test_runner=TEST_RUNNER,
    test_package=test_package)


def run_all_instrumentations(target_instrumentations):
    for i, runner in enumerate(target_instrumentations):
        try:
            pyanadroid_cmd = 'pynadroid  -run -t Custom --n_times 1 -it AnnotationOriented  -cmd  '
            cmd = pyanadroid_cmd + f"\"{build_exec_cmd(args_obj=runner)}\""
            print(cmd)
            #run_command(cmd)
            print(f"\n--- Finished running {runner} ---")
        except subprocess.CalledProcessError:
            print(f"\n--- Failed to run {runner}. See error output above. ---")
            # Continue to the next one if it fails
    print("\nAll benchmark tasks completed.")
    

def run_individual_instrumentations():
    tests_to_execute = {
        "com.sanad.benchmark.ExampleNonJetpackFibBenchmarkTests": [
            'benchFibIterativeNoJetpack',
            'benchFibRecursiveNoJetpack'
        ],
        "com.sanad.benchmark.ExampleJetpackFibBenchmarkTests": [
            'benchFibIterative',
            'benchFibRecursive'
        ]}
    for test_class, methods in tests_to_execute.items():
        for method in methods:
            try:
                pyanadroid_cmd = 'pynadroid  -run -t Custom --n_times 1 -it AnnotationOriented  -cmd  '
                cmd = pyanadroid_cmd + f"\"{build_exec_cmd(test_class=f"{test_class}#{method}")}\""
                print(cmd)
                #run_command(cmd)
                print(f"\n--- Finished running {TEST_RUNNER} for {test_class}#{method} ---")
            except subprocess.CalledProcessError:
                print(f"\n--- Failed to run {TEST_RUNNER} for {test_class}#{method}. See error output above. ---")
                # Continue to the next one if it fails
    print("\nAll benchmark tasks completed.")




def find_benchmark_apk(start_dir):
    """Recursively finds an APK with 'benchmark' in its name."""
    print(f"Searching for benchmark APK in '{os.path.abspath(start_dir)}'...")
    for root, _, files in os.walk(start_dir):
        for file in files:
            # Look for an AndroidTest APK specifically, as they are most common for benchmarks
            if "benchmark" in file.lower() and file.endswith("-androidTest.apk"):
                print(f"Found potential benchmark APK: {file}")
                return os.path.join(root, file)

    # Fallback if no '-androidTest.apk' is found
    for root, _, files in os.walk(start_dir):
        for file in files:
            if "benchmark" in file.lower() and file.endswith(".apk"):
                print(f"Found fallback benchmark APK: {file}")
                return os.path.join(root, file)

    return None

def main():
    """Main script logic."""
    # 1. Check for connected devices
    print("Checking for connected devices...")
    devices_output = run_command("adb devices")
    # Split output into lines and ignore the header line "List of devices attached"
    devices = devices_output.strip().split('\n')[1:]
    if not devices or "device" not in devices[0]:
        print("Error: No Android device connected or authorized.")
        print("Please connect a device and enable USB debugging.")
        sys.exit(1)
    print(f"Found device(s):\n{devices_output}\n")


    # 2. Find the benchmark APK
    project_root = "." # Assumes script is run from the project root
    apk_path = find_benchmark_apk(project_root)

    if not apk_path:
        print("Error: Could not find any APK with 'benchmark' in its name.")
        sys.exit(1)

    print(f"\nFound benchmark APK at: {apk_path}\n")

    # 3. Install the APK
    print("Installing the APK... (This may take a moment)")
    # Use '-r' to allow reinstallation of an existing app
    install_output = run_command(f'adb install -r "{apk_path}"')
    print("Installation successful.\n")

    # 4. List all instrumentations to find the target package
    print("Listing all instrumentations on the device...")
    instrumentations_output = run_command("adb shell pm list instrumentation")

    # We need a package name to search for. We can infer it from the APK path.
    # e.g., 'com.sanad.gpt4o.benchmark'
    # This is a heuristic and might need adjustment for complex project structures.
    try:
        # A common package name structure is in the path
        package_name = [part for part in apk_path.split(os.sep) if 'com.' in part or 'io.' in part]
        if not package_name:
            # Let's try to derive it from the output
            # A typical instrumentation line looks like:
            # instrumentation:com.sanad.gpt4o.benchmark.test/androidx.benchmark.junit4.AndroidBenchmarkRunner (target=com.sanad.gpt4o.benchmark)
            # We are looking for the package name of our benchmark.
            benchmark_package_name = "benchmark" # A simple keyword to find our package
        else:
            # A bit of guesswork here
             benchmark_package_name = "benchmark"

        print(f"Searching for instrumentations related to '{benchmark_package_name}'...")
        target_instrumentations = [
            line.split()[0] # Extract the component name like "com.example.test/runner"
            for line in instrumentations_output.split('\n')
            if benchmark_package_name in line
        ]
    except IndexError:
        target_instrumentations = []


    if not target_instrumentations:
        print("\nError: Could not find any instrumentation runner related to 'benchmark'.")
        print("Please check if your benchmark module is correctly configured.")
        print("Full instrumentation list:")
        print(instrumentations_output)
        sys.exit(1)

    run_individual_instrumentations()
    #run_all_instrumentations(target_instrumentations)


if __name__ == "__main__":
    main()