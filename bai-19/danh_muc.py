import json
from danh_muc import category_report

MONTH_7_JSON = """
{
  "name": "Tháng 7",
  "items": [
    {
      "name": "Ăn uống",
      "items": [
        150000,
        {
          "name": "Cà phê",
          "items": [35000, -10000]
        },
        90000
      ]
    },
    {
      "name": "Di chuyển",
      "items": [
        {
          "name": "Xe ôm",
          "items": [30000, 20000]
        }
      ]
    },
    {
      "name": "Giải trí",
      "items": []
    }
  ]
}
"""


def node_to_category(node) -> tuple[str, list] | int:
    """Chuyển đệ quy node đọc từ JSON (dict hoặc int) sang cấu trúc (tên, list) của danh_muc."""
    if isinstance(node, dict):
        name = node["name"]
        raw_items = node.get("items", [])
        converted_items = [node_to_category(child) for child in raw_items]
        return (name, converted_items)
    return node


if __name__ == "__main__":
    parsed = json.loads(MONTH_7_JSON)
    thang_7 = node_to_category(parsed)
    print(category_report(thang_7))