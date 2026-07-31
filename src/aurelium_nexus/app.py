"""Aurelium Nexus application entry point."""


def build_welcome_message(product_name: str) -> str:
    """Create the initial Aurelium Nexus status message."""
    normalized_name = product_name.strip()

    if not normalized_name:
        raise ValueError("Product name must not be empty.")

    return f"{normalized_name}: Azure AI engineering environment is ready."


def main() -> None:
    """Run the initial Aurelium Nexus application."""
    message = build_welcome_message("Aurelium Nexus")
    print(message)


if __name__ == "__main__":
    main()
