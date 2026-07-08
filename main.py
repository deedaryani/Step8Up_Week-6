from readme_generator.questions import ProjectQuestionnaire
from readme_generator.generator import ReadmeGenerator
 
 
def main():
    print("README Generator")
    print("Answer the following questions to build your README.\n")
 
    try:
        questionnaire = ProjectQuestionnaire()
        project = questionnaire.run()
    except KeyboardInterrupt:
        print("\nCancelled. No README was generated.")
        return
 
    generator = ReadmeGenerator(project)
    output_path = generator.write()
 
    print(f"\nREADME generated at: {output_path.resolve()}")
 
 
if __name__ == "__main__":
    main()