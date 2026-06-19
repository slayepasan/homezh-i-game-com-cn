import json
import os
from datetime import datetime


def gather_site_profile(site_name: str, homepage: str, tags: list, description: str) -> dict:
    """Assemble a structured profile for a given site."""
    return {
        "site_name": site_name,
        "homepage": homepage,
        "tags": tags,
        "description": description,
        "generated_at": datetime.utcnow().isoformat() + "Z"
    }


def format_profile_as_markdown(profile: dict) -> str:
    """Convert a site profile dict into a human-readable Markdown block."""
    lines = []
    lines.append(f"## {profile['site_name']}")
    lines.append(f"- **URL**: [{profile['homepage']}]({profile['homepage']})")
    tags_str = ", ".join(profile.get("tags", []))
    lines.append(f"- **Tags**: {tags_str}")
    lines.append(f"- **Description**: {profile['description']}")
    lines.append(f"- *Profile generated at: {profile['generated_at']}*")
    return "\n".join(lines)


def load_all_site_profiles() -> list:
    """Return a list of pre-defined site profiles."""
    return [
        {
            "site_name": "爱游戏",
            "homepage": "https://homezh-i-game.com.cn",
            "tags": ["游戏", "娱乐", "中文"],
            "description": "专注于提供优质游戏内容与互动体验的中文平台。"
        },
        {
            "site_name": "示例站点A",
            "homepage": "https://example-a.com",
            "tags": ["示例", "演示"],
            "description": "仅用于演示结构。"
        },
        {
            "site_name": "示例站点B",
            "homepage": "https://example-b.org",
            "tags": ["示例", "测试"],
            "description": "第二个演示条目。"
        }
    ]


def build_summary_metadata(profiles: list) -> dict:
    """Generate summary-level metadata from all profiles."""
    all_tags = set()
    for p in profiles:
        for t in p.get("tags", []):
            all_tags.add(t)
    return {
        "site_count": len(profiles),
        "unique_tags": sorted(all_tags),
        "summarized_at": datetime.utcnow().isoformat() + "Z"
    }


def render_full_summary(profiles: list) -> str:
    """Render a complete structured summary with metadata and per-site profiles."""
    metadata = build_summary_metadata(profiles)
    lines = []
    lines.append("# 站点资料结构化摘要\n")
    lines.append("## 元数据")
    lines.append(f"- 收录站点数: {metadata['site_count']}")
    lines.append(f"- 全部标签: {', '.join(metadata['unique_tags'])}")
    lines.append(f"- 生成时间: {metadata['summarized_at']}\n")
    lines.append("---\n")
    for idx, profile in profiles:
        lines.append(format_profile_as_markdown(profile))
        if idx < len(profiles) - 1:
            lines.append("")
    return "\n".join(lines)


def export_summary_to_json(profiles: list) -> str:
    """Export the combined summary as a JSON string."""
    output = {
        "meta": build_summary_metadata(profiles),
        "sites": profiles
    }
    return json.dumps(output, ensure_ascii=False, indent=2)


def main():
    profiles = load_all_site_profiles()
    markdown_summary = render_full_summary(profiles)
    print(markdown_summary)
    print("\n\n=== JSON 导出 ===\n")
    json_output = export_summary_to_json(profiles)
    print(json_output)


if __name__ == "__main__":
    main()