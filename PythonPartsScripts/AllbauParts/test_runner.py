# Initial development – Allbau Software GmbH, http://www.allplan-tools.de

import unittest
import utest_ConvertToFeetInches



testLoad = unittest.TestLoader()
suites = testLoad.loadTestsFromModule(utest_ConvertToFeetInches)

# Loads all the tests from a specific class or even method
# suites = testLoad.loadTestsFromName(“utest_ConvertToFeetInches.ConvertToFeetInchesTest”)

runner = unittest.TextTestRunner(verbosity=2)
testResult = unittest.TestResult()
testResult = runner.run(suites)

print("errors")
print(len(testResult.errors))
print("failures")
print(len(testResult.failures))
print("skipped")
print(len(testResult.skipped))
print("testsRun")
print(testResult.testsRun)


