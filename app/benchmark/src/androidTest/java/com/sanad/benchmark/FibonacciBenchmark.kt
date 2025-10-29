package com.sanad.benchmark

import androidx.benchmark.junit4.BenchmarkRule
import androidx.benchmark.junit4.measureRepeated
import androidx.test.ext.junit.runners.AndroidJUnit4
import com.sanad.fibonacci_library.utils.Utils.iterativeFibonacci
import com.sanad.fibonacci_library.utils.Utils.recursiveFibonacci
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class SampleBenchmark {

    @get:Rule
    val benchmarkRule = BenchmarkRule()

    val fibArg = BuildConfig.FIB_ARG

    @Test
    fun benchmarkFibRecursive() {
        benchmarkRule.measureRepeated {
            recursiveFibonacci(fibArg)
        }
    }

    @Test
    fun benchmarkFibIterative() {
        benchmarkRule.measureRepeated {
            iterativeFibonacci(fibArg)
        }
    }
}
