#!/bin/bash

echo "=================================================="
echo "Testing Enhanced Main Pipeline"
echo "=================================================="
echo ""

# Verify environment
echo "✅ Checking environment variables..."
python3 -c "
import os
from dotenv import load_dotenv
load_dotenv()
print(f'FRONTEND_REPO_PATH: {os.getenv(\"FRONTEND_REPO_PATH\")}')
print(f'MAX_BACKFEED_ITERATIONS: {os.getenv(\"MAX_BACKFEED_ITERATIONS\")}')
"
echo ""

# Run enhanced pipeline
echo "🚀 Running enhanced pipeline..."
echo ""

cd /Users/abhishek.kumar.004/Desktop/text-to-sql-powerhouse/finals_updated

python3 main.py \
  --module "PaymentLinks" \
  --summary "Click Create Link button and fill amount with 100" \
  --output "./test_enhanced_output"

echo ""
echo "=================================================="
echo "✅ Test Complete"
echo "=================================================="
echo ""

# Show generated files
echo "📁 Generated Files:"
ls -lh test_enhanced_output/PaymentLinks* 2>/dev/null || echo "No files generated"
echo ""

# Show test cases if generated
if [ -f "test_enhanced_output/PaymentLinks_test_cases.json" ]; then
    echo "📋 Test Cases Generated:"
    python3 -c "
import json
with open('test_enhanced_output/PaymentLinks_test_cases.json') as f:
    data = json.load(f)
    print(f'  Total Test Cases: {data.get(\"total_test_cases\", 0)}')
    print(f'  Coverage: {data.get(\"coverage_percentage\", 0)}%')
    print(f'  Quality Features: {data.get(\"quality_features_enabled\", {})}')
"
fi

echo ""
echo "Done!"
