# M03T06 TASK 22 - SORTING & SEARCHING
# Auto-Graded Task 2: Modifying Sorting Method

def merge_sort(items):
    items_lenght = len(items)
    temporary_storage = [None]*items_lenght
    size_of_subsections = 1

    while size_of_subsections < items_lenght:
        for i in range(0, items_lenght, size_of_subsections*2):
            first_section_start, first_section_end = i, min(
                i + size_of_subsections, items_lenght
            )
            second_section_start, second_section_end = first_section_end, min(
                first_section_end + size_of_subsections, items_lenght
            )
            sections = (first_section_start, first_section_end), (
                second_section_start,
                second_section_end
            )
            merge(items,sections,temporary_storage)
        size_of_subsections *= 2
    return items

def merge(items, sections, temporary_storage):
    (first_section_start, first_section_end),(
        second_section_start,
        second_section_end,
    ) = sections

    left_index = first_section_start
    right_index = second_section_start
    temp_index = 0

    while left_index < first_section_end or right_index < second_section_end:
        if left_index < first_section_end and right_index < second_section_end:
            # This is where the change needs to be made: Only compare the length 
            # (size) of the elements/string list and bring the largest one to the left index
            if len(items[left_index]) >= len(items[right_index]): # '>=' was choosen so it keeps the original order
                temporary_storage[temp_index] = items[left_index]  # in case both strings have the same length
                left_index += 1
            else:
                temporary_storage[temp_index] = items[right_index]
                right_index += 1
            temp_index += 1 

        elif left_index < first_section_end:
            for i in range(left_index, first_section_end):
                temporary_storage[temp_index] = items[left_index]
                left_index += 1
                temp_index += 1

        else:
            for i in range(right_index, second_section_end):
                temporary_storage[temp_index] = items[right_index]
                right_index += 1
                temp_index += 1

    for i in range(temp_index):
        items[first_section_start + i] = temporary_storage[i]

example_list1 = ["Yellow Fried Plantains","Coffee and Almond Croissant with Granola", "Cheeseburger"]
example_list2 = ["Mergin methods", "Sorting Methods", "Searching Methods"]
example_list3 = ["Short string", "Medium-size string", "Very very very, really very long string"]
sorted_list1 = merge_sort(example_list1)
sorted_list2 = merge_sort(example_list2)
sorted_list3 = merge_sort(example_list3)
print(sorted_list1)
print(sorted_list2)
print(sorted_list3)