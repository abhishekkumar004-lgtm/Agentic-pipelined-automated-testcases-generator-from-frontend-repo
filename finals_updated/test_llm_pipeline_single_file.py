#!/usr/bin/env python3
"""
Test LLM Pipeline on a Single File

Quick test to verify the pipeline works end-to-end:
1. Creates a sample ReScript file
2. Runs Phase 1: LLM extraction
3. Runs Phase 2: Database ingestion
4. Shows results

Usage:
    python test_llm_pipeline_single_file.py --api-key your-openai-key
"""

import sys
import os
import argparse
import subprocess
import shutil
from pathlib import Path
import json

def create_test_file(test_dir: Path) -> Path:
    """Create a sample ReScript file for testing"""

    test_file = test_dir / "TestComponent.res"

    sample_code = """@react.component
let make = (~email, ~password, ~onSubmit) => {
  let (isModalOpen, setIsModalOpen) = React.useState(false)
  let (isLoading, setIsLoading) = React.useState(false)
  let (emailError, setEmailError) = React.useState(None)

  let handleEmailChange = e => {
    let value = e->ReactEvent.Form.target##value
    setEmailError(None)
    value
  }

  let handleSubmit = e => {
    ReactEvent.Form.preventDefault(e)
    setIsLoading(true)

    fetchApi("/api/login", {
      "method": "POST",
      "body": Js.Dict.fromList([
        ("email", email),
        ("password", password)
      ])
    })
    ->Promise.then(result => {
      setIsLoading(false)
      setIsModalOpen(true)
      onSubmit(result)
    })
    ->Promise.catch(error => {
      setIsLoading(false)
      setEmailError(Some("Invalid credentials"))
    })
  }

  let openModal = () => setIsModalOpen(true)
  let closeModal = () => setIsModalOpen(false)

  <div className="login-container">
    <ReactFinalForm.Form
      onSubmit={handleSubmit}
      initialValues={Js.Dict.empty()}
      render={({handleSubmit, pristine, invalid}) => {
        <form onSubmit={e => handleSubmit(e)}>
          <div className="form-group">
            <label> {"Email"}->React.string </label>
            <Field
              name="email"
              component="input"
              type="email"
              ~isRequired=true
              validate={value => {
                switch (value->Js.String.length > 0) {
                | true => None
                | false => Some("Email is required")
                }
              }}
            />
          </div>

          <div className="form-group">
            <label> {"Password"}->React.string </label>
            <Field
              name="password"
              component="input"
              type="password"
              ~isRequired=true
            />
          </div>

          <button
            type="submit"
            disabled={pristine || invalid || isLoading}
            className={className({disabled: pristine || invalid || isLoading})}
          >
            {isLoading ? "Loading..." : "Login"}->React.string
          </button>

          <button
            type="button"
            onClick={_ => openModal()}
            className="secondary-button"
          >
            {"Forgot Password?"}->React.string
          </button>
        </form>
      }}
    />

    {isModalOpen ?
      <div className="modal-overlay">
        <div className="modal-content">
          <h2> {"Reset Password"}->React.string </h2>
          <p> {"Enter your email to reset password"}->React.string </p>
          <button onClick={_ => closeModal()}>
            {"Close"}->React.string
          </button>
        </div>
      </div>
      : React.null
    }
  </div>
}
"""

    test_file.write_text(sample_code)
    print(f"✅ Created test file: {test_file}")
    return test_file


def run_phase_1(test_file: Path, output_json: Path, api_key: str) -> bool:
    """Run Phase 1: LLM Pattern Extraction"""

    print("\n" + "=" * 80)
    print("🧠 PHASE 1: LLM PATTERN EXTRACTION")
    print("=" * 80)

    cmd = [
        sys.executable,
        "improvements/llm_pattern_relationship_extractor.py",
        "--repo", str(test_file.parent),
        "--output", str(output_json)
    ]

    if api_key:
        cmd.extend(["--api-key", api_key])
        os.environ['OPENAI_API_KEY'] = api_key

    print(f"Running: {' '.join(cmd)}")

    try:
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        print(result.stdout)

        if output_json.exists():
            with open(output_json, 'r') as f:
                data = json.load(f)

            print("\n📊 Phase 1 Results:")
            print(f"  Patterns extracted: {len(data.get('patterns', {}))}")
            print(f"  Relationships extracted: {len(data.get('relationships', {}))}")
            print(f"  Selectors extracted: {len(data.get('selectors', {}))}")

            if data.get('patterns'):
                print("\n  Sample Patterns:")
                for i, (pid, p) in enumerate(list(data['patterns'].items())[:3]):
                    print(f"    {i+1}. {p.get('description', 'Unknown')} ({p.get('importance', 'N/A')})")
                    print(f"       Regex: {p.get('regex_pattern', 'N/A')[:80]}...")

            if data.get('relationships'):
                print("\n  Sample Relationships:")
                for i, (rid, r) in enumerate(list(data['relationships'].items())[:3]):
                    print(f"    {i+1}. {r.get('type', 'Unknown')}: {r.get('description', 'N/A')}")

        print("\n✅ Phase 1 completed successfully")
        return True

    except subprocess.CalledProcessError as e:
        print(f"\n❌ Phase 1 failed")
        print(f"stdout: {e.stdout}")
        print(f"stderr: {e.stderr}")
        return False


def run_phase_2(test_file: Path, patterns_json: Path, vector_db: Path) -> bool:
    """Run Phase 2: Database Ingestion"""

    print("\n" + "=" * 80)
    print("📦 PHASE 2: DATABASE INGESTION")
    print("=" * 80)

    cmd = [
        sys.executable,
        "run_llm_enhanced_ingestion.py",
        "--repo", str(test_file.parent),
        "--patterns-json", str(patterns_json),
        "--vector-db", str(vector_db)
    ]

    print(f"Running: {' '.join(cmd)}")

    try:
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        print(result.stdout)

        # Check if vector DB was created
        if vector_db.exists():
            print("\n✅ Phase 2 completed successfully")
            print(f"📁 Vector DB created at: {vector_db}")
            return True
        else:
            print("\n⚠️  Phase 2 completed but vector DB not found")
            return False

    except subprocess.CalledProcessError as e:
        print(f"\n❌ Phase 2 failed")
        print(f"stdout: {e.stdout}")
        print(f"stderr: {e.stderr}")
        return False


def main():
    parser = argparse.ArgumentParser(description='Test LLM Pipeline on Single File')

    parser.add_argument('--api-key', type=str, help='OpenAI API key (or set OPENAI_API_KEY env var)')
    parser.add_argument('--test-dir', type=str, default='./test_llm_pipeline',
                       help='Test directory (will be created)')
    parser.add_argument('--clean', action='store_true',
                       help='Clean up test files after completion')

    args = parser.parse_args()

    # Get API key
    api_key = args.api_key or os.getenv('OPENAI_API_KEY')

    if not api_key:
        print("❌ No OpenAI API key provided")
        print("   Set OPENAI_API_KEY environment variable or use --api-key")
        sys.exit(1)

    # Create test directory
    test_dir = Path(args.test_dir)
    test_dir.mkdir(exist_ok=True)

    print("=" * 80)
    print("🧪 TESTING LLM PIPELINE ON SINGLE FILE")
    print("=" * 80)
    print(f"Test directory: {test_dir}")

    try:
        # Step 1: Create test file
        print("\n📝 Step 1: Creating test ReScript file...")
        test_file = create_test_file(test_dir)

        # Step 2: Run Phase 1
        output_json = test_dir / "patterns.json"
        phase1_success = run_phase_1(test_file, output_json, api_key)

        if not phase1_success:
            print("\n❌ Test failed at Phase 1")
            if args.clean:
                shutil.rmtree(test_dir, ignore_errors=True)
            sys.exit(1)

        # Step 3: Run Phase 2
        vector_db = test_dir / "vector_db"
        phase2_success = run_phase_2(test_file, output_json, vector_db)

        if not phase2_success:
            print("\n❌ Test failed at Phase 2")
            if args.clean:
                shutil.rmtree(test_dir, ignore_errors=True)
            sys.exit(1)

        # Success!
        print("\n" + "=" * 80)
        print("✅ TEST PASSED!")
        print("=" * 80)
        print("\n📁 Test artifacts:")
        print(f"  Test file: {test_file}")
        print(f"  Patterns JSON: {output_json}")
        print(f"  Vector DB: {vector_db}")

        if not args.clean:
            print(f"\n💡 To clean up test files, run:")
            print(f"   rm -rf {test_dir}")
        else:
            print("\n🧹 Cleaning up test files...")
            shutil.rmtree(test_dir, ignore_errors=True)
            print("✅ Cleanup complete")

        print("\n🎉 Pipeline test successful! Ready to run on full repository.")

    except KeyboardInterrupt:
        print("\n\n⚠️  Test interrupted by user")
        if args.clean:
            shutil.rmtree(test_dir, ignore_errors=True)
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}", exc_info=True)
        if args.clean:
            shutil.rmtree(test_dir, ignore_errors=True)
        sys.exit(1)


if __name__ == "__main__":
    main()