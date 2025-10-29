package com.sanad.benchmark;

import static com.sanad.fibonacci_library.utils.Utils.iterativeFibonacci;
import static com.sanad.fibonacci_library.utils.Utils.recursiveFibonacci;

import androidx.test.ext.junit.runners.AndroidJUnit4;

import org.junit.After;
import org.junit.Before;
import org.junit.BeforeClass;
import org.junit.Test;
import org.junit.runner.RunWith;

/**
 * Benchmark, which will execute on an Android device.
 * <p>
 * The while loop will measure the contents of the loop, and Studio will
 * output the result. Modify your code to see how it affects performance.
 */
@RunWith(AndroidJUnit4.class)
public class ExampleNonJetpackFibBenchmarkTests {

    public static final int fibArg = BuildConfig.FIB_ARG;
    public static final int iterCount = BuildConfig.ITER_COUNT;
    public static final int sleep_after_each_test = 5;


    @After
    public void afterEachTest(){
        try {
            Thread.sleep(sleep_after_each_test);
        } catch (InterruptedException e) {
            throw new RuntimeException(e);
        }
    }

    @BeforeClass
    public static void warmup() throws Exception{
        int res = 0, result = 0;
        for (int i = 0; i < 5; i++) {
            result = recursiveFibonacci(Math.min(fibArg, 50));
            res = iterativeFibonacci(Math.min(fibArg, 50));
        }
        if (res + result < 0){
            throw new Exception("Wrong implementation");
        }
    }

    @Test
    public void benchFibRecursiveNoJetpack() throws Exception {
        int res = 0;
        for (int i = 0; i < iterCount; i++) {
           res = recursiveFibonacci(fibArg);
        }
        if (res < 0){
            throw new Exception("Wrong implementation");
        }
    }

    @Test
    public void benchFibIterativeNoJetpack() throws Exception {
        int res = 0;
        for (int i = 0; i < iterCount; i++) {
            res = iterativeFibonacci(fibArg);
        }
        if (res < 0){
            throw new Exception("Wrong implementation");
        }
    }
}