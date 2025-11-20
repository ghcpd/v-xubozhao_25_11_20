#!/bin/bash

# Test runner script

echo "Running documentation consistency tests..."

# Activate virtual environment if it exists
if [ -d "venv" ]; then
    source venv/bin/activate
fi

# Run pytest with verbose output
cd tests
python -m pytest test_docs_consistency.py -v --tb=short

# Capture exit code
EXIT_CODE=$?

cd ..

if [ $EXIT_CODE -eq 0 ]; then
    echo ""
    echo "✅ All tests passed!"
else
    echo ""
    echo "❌ Some tests failed. See output above."
fi

exit $EXIT_CODE
