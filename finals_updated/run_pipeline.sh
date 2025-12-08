#!/bin/bash

################################################################################
# Test Generation Pipeline - Interactive Runner
################################################################################
# This script provides an easy interactive interface to run the pipeline
# with all CLI options available as yes/no prompts or text inputs
################################################################################

# Color codes for better UX
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

# Print header
echo -e "${CYAN}"
echo "════════════════════════════════════════════════════════════════"
echo "           TEST GENERATION PIPELINE - Interactive Runner        "
echo "════════════════════════════════════════════════════════════════"
echo -e "${NC}"

################################################################################
# STEP 1: CHOOSE MODE
################################################################################
echo -e "${YELLOW}STEP 1: Choose Generation Mode${NC}"
echo ""
echo "1. PR Mode (analyze BitBucket PR)"
echo "2. Summary Mode (provide module + description)"
echo ""
read -p "Choose mode (1/2): " MODE_CHOICE

if [ "$MODE_CHOICE" == "1" ]; then
    PR_MODE=true
    echo ""
    read -p "Enter PR ID: " PR_ID

    if [ -z "$PR_ID" ]; then
        echo -e "${RED}Error: PR ID is required for PR mode${NC}"
        exit 1
    fi

    ARGS="--pr-mode --pr-id $PR_ID"
    echo -e "${GREEN}✓ Mode: PR-based (PR #$PR_ID)${NC}"
else
    PR_MODE=false
    echo ""
    read -p "Enter Module Name (e.g., Deals, PaymentLinks): " MODULE_NAME

    if [ -z "$MODULE_NAME" ]; then
        echo -e "${RED}Error: Module name is required for summary mode${NC}"
        exit 1
    fi

    echo ""
    read -p "Enter Flow Summary/Description: " SUMMARY

    if [ -z "$SUMMARY" ]; then
        echo -e "${RED}Error: Summary is required for summary mode${NC}"
        exit 1
    fi

    ARGS="--module \"$MODULE_NAME\" --summary \"$SUMMARY\""
    echo -e "${GREEN}✓ Mode: Summary-based (Module: $MODULE_NAME)${NC}"
fi

################################################################################
# STEP 2: INTEGRATION MODE
################################################################################
echo ""
echo -e "${YELLOW}STEP 2: Integration Mode${NC}"
echo ""
echo "Integration mode merges generated tests into existing automation repo."
echo "Without it, tests are saved as standalone files in ./generated_tests/"
echo ""
read -p "Enable integration mode? (y/N): " INTEGRATE_CHOICE

if [[ "$INTEGRATE_CHOICE" =~ ^[Yy]$ ]]; then
    ARGS="$ARGS --integrate-mode"
    echo -e "${GREEN}✓ Integration mode: ENABLED${NC}"

    # Ask for dry run
    echo ""
    read -p "  → Dry run (preview without modifying files)? (y/N): " DRY_RUN_CHOICE
    if [[ "$DRY_RUN_CHOICE" =~ ^[Yy]$ ]]; then
        ARGS="$ARGS --dry-run"
        echo -e "${GREEN}  ✓ Dry run: ENABLED${NC}"
    fi

    # Ask for automation repo path (optional, will use env if not provided)
    echo ""
    echo "  Automation repo path (press Enter to use env variable AUTOMATION_REPO_PATH):"
    read -p "  → Path: " AUTO_REPO_PATH
    if [ ! -z "$AUTO_REPO_PATH" ]; then
        ARGS="$ARGS --automation-repo-path \"$AUTO_REPO_PATH\""
        echo -e "${GREEN}  ✓ Automation repo path: $AUTO_REPO_PATH${NC}"
    else
        echo -e "${BLUE}  ℹ Using AUTOMATION_REPO_PATH from environment${NC}"
    fi

    # Ask for automation DB path
    echo ""
    read -p "  → Automation DB path (press Enter for default: ./automation_repo_vector_db): " AUTO_DB_PATH
    if [ ! -z "$AUTO_DB_PATH" ] && [ "$AUTO_DB_PATH" != "n" ] && [ "$AUTO_DB_PATH" != "N" ]; then
        ARGS="$ARGS --automation-db-path \"$AUTO_DB_PATH\""
        echo -e "${GREEN}  ✓ Automation DB path: $AUTO_DB_PATH${NC}"
    fi
else
    echo -e "${BLUE}✓ Integration mode: DISABLED (standalone files will be generated)${NC}"
fi

################################################################################
# STEP 3: AGENT & QUALITY SETTINGS
################################################################################
echo ""
echo -e "${YELLOW}STEP 3: Agent & Quality Settings${NC}"
echo ""

# Simple mode (disables agents)
read -p "Use simple mode (faster, less accurate, no agents)? (y/N): " SIMPLE_MODE_CHOICE
if [[ "$SIMPLE_MODE_CHOICE" =~ ^[Yy]$ ]]; then
    ARGS="$ARGS --simple-mode"
    echo -e "${GREEN}✓ Simple mode: ENABLED (agents disabled)${NC}"
else
    echo -e "${BLUE}✓ Agent mode: ENABLED (default)${NC}"
fi

# Backfeeding
echo ""
read -p "Enable backfeeding (iterative improvement, slower but higher quality)? (y/N): " BACKFEED_CHOICE
if [[ "$BACKFEED_CHOICE" =~ ^[Yy]$ ]]; then
    ARGS="$ARGS --enable-backfeed"
    echo -e "${GREEN}✓ Backfeeding: ENABLED${NC}"

    read -p "  → Max iterations (press Enter for default: 3): " MAX_ITER
    if [ ! -z "$MAX_ITER" ]; then
        ARGS="$ARGS --max-backfeed-iterations $MAX_ITER"
        echo -e "${GREEN}  ✓ Max iterations: $MAX_ITER${NC}"
    fi
else
    echo -e "${BLUE}✓ Backfeeding: DISABLED${NC}"
fi

################################################################################
# STEP 4: SELECTOR STRATEGY
################################################################################
echo ""
echo -e "${YELLOW}STEP 4: Selector Retrieval Strategy${NC}"
echo ""
echo "The pipeline uses a 3-tier selector strategy:"
echo "  1. Vector DB stored selectors (fast)"
echo "  2. Vector DB code chunks (medium)"
echo "  3. File scanning (slow, optional)"
echo ""

# Frontend repo path
echo "Frontend repo path (for file scanning fallback if Vector DB doesn't have selectors):"
echo "(Press Enter to use env variable FRONTEND_REPO_PATH)"
read -p "→ Path: " FE_REPO_PATH
if [ ! -z "$FE_REPO_PATH" ]; then
    ARGS="$ARGS --frontend-repo-path \"$FE_REPO_PATH\""
    echo -e "${GREEN}✓ Frontend repo path: $FE_REPO_PATH${NC}"
else
    echo -e "${BLUE}✓ Using FRONTEND_REPO_PATH from environment (if set)${NC}"
fi

# Ask about file scanning strategy
echo ""
read -p "Enable file scanning fallback (if Vector DB doesn't find selectors)? (Y/n): " ENABLE_FALLBACK
if [[ "$ENABLE_FALLBACK" =~ ^[Nn]$ ]]; then
    ARGS="$ARGS --skip-xpath-generation"
    echo -e "${YELLOW}✓ File scanning: DISABLED (Vector DB only, may miss some selectors)${NC}"
else
    echo -e "${GREEN}✓ File scanning: ENABLED as fallback${NC}"

    # Ask about selector verification
    echo ""
    read -p "  → Verify selectors in repo files? (y/N): " VERIFY_CHOICE
    if [[ "$VERIFY_CHOICE" =~ ^[Yy]$ ]]; then
        ARGS="$ARGS --verify-selectors"
        echo -e "${GREEN}  ✓ Selector verification: ENABLED${NC}"
    fi
fi

################################################################################
# STEP 5: ADVANCED OPTIONS
################################################################################
echo ""
echo -e "${YELLOW}STEP 5: Advanced Options (Optional)${NC}"
echo ""

# Vector DB path
read -p "Vector DB path (press Enter for default: ./comprehensive_vector_db): " VECTOR_DB_PATH
if [ ! -z "$VECTOR_DB_PATH" ] && [ "$VECTOR_DB_PATH" != "y" ] && [ "$VECTOR_DB_PATH" != "Y" ] && [ "$VECTOR_DB_PATH" != "n" ] && [ "$VECTOR_DB_PATH" != "N" ]; then
    ARGS="$ARGS --vector-db-path \"$VECTOR_DB_PATH\""
    echo -e "${GREEN}✓ Vector DB path: $VECTOR_DB_PATH${NC}"
fi

# Output directory
echo ""
read -p "Output directory (press Enter for default: ./generated_tests): " OUTPUT_DIR
if [ ! -z "$OUTPUT_DIR" ] && [ "$OUTPUT_DIR" != "y" ] && [ "$OUTPUT_DIR" != "Y" ] && [ "$OUTPUT_DIR" != "n" ] && [ "$OUTPUT_DIR" != "N" ]; then
    ARGS="$ARGS --output \"$OUTPUT_DIR\""
    echo -e "${GREEN}✓ Output directory: $OUTPUT_DIR${NC}"
fi

# Min confidence
echo ""
read -p "Minimum selector confidence (press Enter for default: 0.7): " MIN_CONF
if [ ! -z "$MIN_CONF" ] && [ "$MIN_CONF" != "y" ] && [ "$MIN_CONF" != "Y" ] && [ "$MIN_CONF" != "n" ] && [ "$MIN_CONF" != "N" ]; then
    ARGS="$ARGS --min-confidence $MIN_CONF"
    echo -e "${GREEN}✓ Min confidence: $MIN_CONF${NC}"
fi

################################################################################
# STEP 6: REVIEW & EXECUTE
################################################################################
echo ""
echo -e "${YELLOW}════════════════════════════════════════════════════════════════${NC}"
echo -e "${YELLOW}STEP 6: Review & Execute${NC}"
echo -e "${YELLOW}════════════════════════════════════════════════════════════════${NC}"
echo ""
echo -e "${CYAN}Command that will be executed:${NC}"
echo ""
echo -e "${GREEN}python main.py $ARGS${NC}"
echo ""
echo -e "${YELLOW}════════════════════════════════════════════════════════════════${NC}"
echo ""

read -p "Proceed with execution? (Y/n): " PROCEED_CHOICE

if [[ "$PROCEED_CHOICE" =~ ^[Nn]$ ]]; then
    echo -e "${RED}Execution cancelled by user${NC}"
    exit 0
fi

################################################################################
# EXECUTE
################################################################################
echo ""
echo -e "${CYAN}════════════════════════════════════════════════════════════════${NC}"
echo -e "${CYAN}           EXECUTING PIPELINE...${NC}"
echo -e "${CYAN}════════════════════════════════════════════════════════════════${NC}"
echo ""

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    if ! command -v python &> /dev/null; then
        echo -e "${RED}Error: Python is not installed or not in PATH${NC}"
        exit 1
    else
        PYTHON_CMD="python"
    fi
else
    PYTHON_CMD="python3"
fi

# Execute the command
eval "$PYTHON_CMD main.py $ARGS"

EXIT_CODE=$?

################################################################################
# RESULT
################################################################################
echo ""
echo -e "${CYAN}════════════════════════════════════════════════════════════════${NC}"

if [ $EXIT_CODE -eq 0 ]; then
    echo -e "${GREEN}✅ Pipeline completed successfully!${NC}"

    # Show next steps based on mode
    if [[ "$INTEGRATE_CHOICE" =~ ^[Yy]$ ]]; then
        if [[ ! "$DRY_RUN_CHOICE" =~ ^[Yy]$ ]]; then
            echo ""
            echo -e "${YELLOW}Next steps:${NC}"
            echo "1. Review the modified files in your automation repo"
            echo "2. Check the backup files (.backup) if needed"
            echo "3. Run the tests:"
            echo -e "   ${CYAN}cd \$AUTOMATION_REPO_PATH${NC}"
            echo -e "   ${CYAN}pytest src/testcase/ec_dashboard/... -v${NC}"
        else
            echo ""
            echo -e "${YELLOW}This was a DRY RUN - no files were modified${NC}"
            echo "Remove --dry-run to actually integrate the tests"
        fi
    else
        echo ""
        echo -e "${YELLOW}Next steps:${NC}"
        echo "1. Review generated files in ./generated_tests/"
        echo "2. Run the tests:"
        echo -e "   ${CYAN}cd generated_tests${NC}"
        echo -e "   ${CYAN}pytest *_test.py -v${NC}"
    fi
else
    echo -e "${RED}❌ Pipeline failed with exit code: $EXIT_CODE${NC}"
    echo ""
    echo -e "${YELLOW}Check the error messages above for details${NC}"
fi

echo -e "${CYAN}════════════════════════════════════════════════════════════════${NC}"
echo ""
