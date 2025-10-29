# MicroBenchmark Sample

This project is a simple demo of a benchmarking application. It benchmarks non-UI logic through a dedicated library module that contains the code to be measured. A separate benchmark module provides two distinct approaches for benchmarking the app’s non-UI logic, configurable via the module’s `build.gradle` file:

- **SampleBenchmark**: Uses the Jetpack Benchmark Library to implement two benchmarks. This approach delegates performance monitoring and test isolation to the library. However, while it simplifies setup, it may be less flexible and can introduce additional overhead when extending to other metrics (such as energy usage or memory consumption).

- **ExampleNonJetpackFibBenchmarkTests**: A traditional JUnit-based test module allowing greater customization. Here, the entire benchmarking process — including JIT control, cache cleaning, warm-up runs, and other setup operations — is managed directly by the developer.

***

## benchmark.py

This script automates the process of installing the benchmark test APK (the release APK produced from test compilation) on a connected Android device. It allows automated execution and monitoring of each benchmark individually using **pyanadroid**, which integrates with **e-manafa** to measure energy consumption.

The script performs the following steps:
- Installs the generated test APK on the connected device.
- Lists available instrumented benchmark tests.
- Executes all benchmarks in a single batch or runs individual tests by specifying the desired benchmark name for each invocation.


```
python3 benchmark.py
```
