import json
import os

file_name = "example_residents copy.json"
def clear_screen():
  os.system('cls' if os.name == 'nt' else 'clear')

def import_records(file_name):
    with open(str(file_name), 'r') as f:
        record = json.load(f)
    return record


def display_records(record):
    for residents in record['residents']:
        for record_display in residents:
            print(f'{record_display}: {residents[record_display]}')
        print()


def export_records(record_variable, file_name):
    with open(file_name, 'w') as f:
        json.dump(record_variable, f, indent=2)


def add_records(file_name):
    record = import_records(file_name)
    new_dataset = {}
    for residents in record['residents']:
        flag = 0
        for data_types in residents:
            if flag==0:
                id = len(record['residents'])+1
                new_dataset[data_types] = id  
                flag+=1
                continue
            data_entry = input(f"Enter {data_types}: ")
            new_dataset[data_types] = data_entry
        break
    record['residents'].append(new_dataset)
    export_records(record, file_name)


def search(file_name):
    record = import_records(file_name)
    index = dict()
    while True:
        counter = 1
        print("                         Options:\n")
        for resident in record['residents'][0]:
            index[str(counter)] = resident
            index[resident.lower()] = resident.lower()
            print(f'{counter})',resident.ljust(30), end='')
            if counter % 3 == 0:
                print()
            counter += 1
        try:
            search_by = input("\nEnter An Option: ").lower()
            search_by = index[search_by].lower()
            break
        except:
            print("\n               !!!Wrong Option!!!")
            print("                    Try Again \n")


    search_element = input(f"\nEnter {search_by.title()} To Search: ").lower()
    counter = 1
    for residents in record['residents']:
        for keys in residents:
            if isinstance(residents[keys], int):
                if search_element.lower() == str(residents[keys]).lower() and search_by == str(keys).lower():
                    if counter == 1:
                        print("\n           MATCHES FOUND")
                    print("\n________________________________________")
                    print()
                    print(f"             MATCH {counter}")
                    print("________________________________________")
                    for indi_records in residents:
                        print(f"{indi_records}: {residents[indi_records]}")
                    print("________________________________________")
                    counter+=1
            elif search_element.lower() in str(residents[keys]).lower() and search_by == str(keys).lower():                
                if counter == 1:
                    print("\n           MATCHES FOUND")
                    print("________________________________________")
                print()
                print(f"             MATCH {counter}")
                print("________________________________________")
                for indi_records in residents:
                    print(f"{indi_records}: {residents[indi_records]}")
                print("________________________________________")
                counter+=1
    if counter ==1:
        print("\n NO MATCH FOUND!!!")
        return False
    else:
        return True
    

def delete(file_name):
    found = search(file_name)
    if found == True:
        data_to_delete_from = import_records(file_name)
        id_to_delete = int(input("\nEnter Id To Delete From Matches: "))
        del data_to_delete_from['residents'][id_to_delete-1]
        export_records(data_to_delete_from, file_name)


def update(file_name):
    found = search(file_name)
    if found == True:
        data_to_update_from = import_records(file_name)
        id_to_update = int(input("Enter Id To Update From Matches: "))
        new_data = dict()
        selected_data = data_to_update_from['residents'][id_to_update-1]
        for elements in selected_data:
            if elements.lower() == 'id':
                new_data['Id'] = id_to_update
                continue
            datas = input(f"Enter {elements}: ")
            if datas == '':
                new_data[elements] = selected_data[elements]
            else:
                new_data[elements] = datas
        del data_to_update_from['residents'][id_to_update-1]
        data_to_update_from['residents'].append(new_data)
        export_records(data_to_update_from,file_name)


        
def main():
        print('''
        ███████╗██╗    ██╗ █████╗ ███████╗████████╗██╗██╗  ██╗   ██╗  ██╗ ██████╗ ███████╗████████╗███████╗██╗     
        ██╔════╝██║    ██║██╔══██╗██╔════╝╚══██╔══╝██║██║ ██╔╝   ██║  ██║██╔═══██╗██╔════╝╚══██╔══╝██╔════╝██║     
        ███████╗██║ █╗ ██║███████║███████╗   ██║   ██║█████╔╝    ███████║██║   ██║███████╗   ██║   █████╗  ██║     
        ╚════██║██║███╗██║██╔══██║╚════██║   ██║   ██║██╔═██╗    ██╔══██║██║   ██║╚════██║   ██║   ██╔══╝  ██║     
        ███████║╚███╔███╔╝██║  ██║███████║   ██║   ██║██║  ██╗   ██║  ██║╚██████╔╝███████║   ██║   ███████╗███████╗
        ╚══════╝ ╚══╝╚══╝ ╚═╝  ╚═╝╚══════╝   ╚═╝   ╚═╝╚═╝  ╚═╝   ╚═╝  ╚═╝ ╚═════╝ ╚══════╝   ╚═╝   ╚══════╝╚══════╝

                                Options:

                                        SEARCH (S)                      ADD (A)

                                        UPDATE (U)                      DELETE (D)


        ''')

        option = input('Enter An Option: ').lower()

        while True:
            if option == 'search' or option == 's':
                clear_screen()
                print('''
                ███████╗██╗    ██╗ █████╗ ███████╗████████╗██╗██╗  ██╗   ██╗  ██╗ ██████╗ ███████╗████████╗███████╗██╗     
                ██╔════╝██║    ██║██╔══██╗██╔════╝╚══██╔══╝██║██║ ██╔╝   ██║  ██║██╔═══██╗██╔════╝╚══██╔══╝██╔════╝██║     
                ███████╗██║ █╗ ██║███████║███████╗   ██║   ██║█████╔╝    ███████║██║   ██║███████╗   ██║   █████╗  ██║     
                ╚════██║██║███╗██║██╔══██║╚════██║   ██║   ██║██╔═██╗    ██╔══██║██║   ██║╚════██║   ██║   ██╔══╝  ██║     
                ███████║╚███╔███╔╝██║  ██║███████║   ██║   ██║██║  ██╗   ██║  ██║╚██████╔╝███████║   ██║   ███████╗███████╗
                ╚══════╝ ╚══╝╚══╝ ╚═╝  ╚═╝╚══════╝   ╚═╝   ╚═╝╚═╝  ╚═╝   ╚═╝  ╚═╝ ╚═════╝ ╚══════╝   ╚═╝   ╚══════╝╚══════╝

                                                                ╔═╗╔═╗╔═╗╦═╗╔═╗╦ ╦
                                                                ╚═╗║╣ ╠═╣╠╦╝║  ╠═╣
                                                                ╚═╝╚═╝╩ ╩╩╚═╚═╝╩ ╩


                ''')
                search(file_name)
                search_again = input("\n Do You Want To Search Again? (Yes/No): ")
                if search_again.lower()=="y" or search_again.lower()=="yes":
                    continue
                else:
                    print("\n End Of Program")
                    break

            elif option == 'update' or option == 'u':
                clear_screen()
                print('''
                ███████╗██╗    ██╗ █████╗ ███████╗████████╗██╗██╗  ██╗   ██╗  ██╗ ██████╗ ███████╗████████╗███████╗██╗     
                ██╔════╝██║    ██║██╔══██╗██╔════╝╚══██╔══╝██║██║ ██╔╝   ██║  ██║██╔═══██╗██╔════╝╚══██╔══╝██╔════╝██║     
                ███████╗██║ █╗ ██║███████║███████╗   ██║   ██║█████╔╝    ███████║██║   ██║███████╗   ██║   █████╗  ██║     
                ╚════██║██║███╗██║██╔══██║╚════██║   ██║   ██║██╔═██╗    ██╔══██║██║   ██║╚════██║   ██║   ██╔══╝  ██║     
                ███████║╚███╔███╔╝██║  ██║███████║   ██║   ██║██║  ██╗   ██║  ██║╚██████╔╝███████║   ██║   ███████╗███████╗
                ╚══════╝ ╚══╝╚══╝ ╚═╝  ╚═╝╚══════╝   ╚═╝   ╚═╝╚═╝  ╚═╝   ╚═╝  ╚═╝ ╚═════╝ ╚══════╝   ╚═╝   ╚══════╝╚══════╝

                                                                ╦ ╦╔═╗╔╦╗╔═╗╔╦╗╔═╗
                                                                ║ ║╠═╝ ║║╠═╣ ║ ║╣ 
                                                                ╚═╝╩  ═╩╝╩ ╩ ╩ ╚═╝


                ''')
                update(file_name)
                update_again = input("\n Do You Want To Update Again? (Yes/No): ")
                if update_again.lower()=="y" or update_again.lower()=="yes":
                    continue
                else:
                    print("\n End Of Program")
                    break
            elif option == 'delete' or option == 'd':
                clear_screen()
                print('''
                ███████╗██╗    ██╗ █████╗ ███████╗████████╗██╗██╗  ██╗   ██╗  ██╗ ██████╗ ███████╗████████╗███████╗██╗     
                ██╔════╝██║    ██║██╔══██╗██╔════╝╚══██╔══╝██║██║ ██╔╝   ██║  ██║██╔═══██╗██╔════╝╚══██╔══╝██╔════╝██║     
                ███████╗██║ █╗ ██║███████║███████╗   ██║   ██║█████╔╝    ███████║██║   ██║███████╗   ██║   █████╗  ██║     
                ╚════██║██║███╗██║██╔══██║╚════██║   ██║   ██║██╔═██╗    ██╔══██║██║   ██║╚════██║   ██║   ██╔══╝  ██║     
                ███████║╚███╔███╔╝██║  ██║███████║   ██║   ██║██║  ██╗   ██║  ██║╚██████╔╝███████║   ██║   ███████╗███████╗
                ╚══════╝ ╚══╝╚══╝ ╚═╝  ╚═╝╚══════╝   ╚═╝   ╚═╝╚═╝  ╚═╝   ╚═╝  ╚═╝ ╚═════╝ ╚══════╝   ╚═╝   ╚══════╝╚══════╝

                                                        ╔╦╗╔═╗╦  ╔═╗╔╦╗╔═╗
                                                        ║║╣║╣ ║  ║╣  ║ ║╣ 
                                                        ═╩╝╚═╝╩═╝╚═╝ ╩ ╚═╝


                ''')

                delete(file_name)
                delete_again = input("\n Do You Want To Delete Again? (Yes/No): ")
                if delete_again.lower()=="y" or delete_again.lower()=="yes":
                    continue
                else:
                    print("\n End Of Program")
                    break
            elif option == 'add' or option == 'a':
                clear_screen()
                print('''
                ███████╗██╗    ██╗ █████╗ ███████╗████████╗██╗██╗  ██╗   ██╗  ██╗ ██████╗ ███████╗████████╗███████╗██╗     
                ██╔════╝██║    ██║██╔══██╗██╔════╝╚══██╔══╝██║██║ ██╔╝   ██║  ██║██╔═══██╗██╔════╝╚══██╔══╝██╔════╝██║     
                ███████╗██║ █╗ ██║███████║███████╗   ██║   ██║█████╔╝    ███████║██║   ██║███████╗   ██║   █████╗  ██║     
                ╚════██║██║███╗██║██╔══██║╚════██║   ██║   ██║██╔═██╗    ██╔══██║██║   ██║╚════██║   ██║   ██╔══╝  ██║     
                ███████║╚███╔███╔╝██║  ██║███████║   ██║   ██║██║  ██╗   ██║  ██║╚██████╔╝███████║   ██║   ███████╗███████╗
                ╚══════╝ ╚══╝╚══╝ ╚═╝  ╚═╝╚══════╝   ╚═╝   ╚═╝╚═╝  ╚═╝   ╚═╝  ╚═╝ ╚═════╝ ╚══════╝   ╚═╝   ╚══════╝╚══════╝

                                                        ╔═╗╔╦╗╔╦╗
                                                        ╠═╣ ║║ ║║
                                                        ╩ ╩═╩╝═╩╝


                ''')
                add_records(file_name)
                add_again = input("\n Do You Want To Add Again? (Yes/No): ")
                if add_again.lower()=="y" or add_again.lower()=="yes":
                    continue
                else:
                    print("\n End Of Program")
                    break
            else:
                clear_screen()
                print('''
                ███████╗██╗    ██╗ █████╗ ███████╗████████╗██╗██╗  ██╗   ██╗  ██╗ ██████╗ ███████╗████████╗███████╗██╗     
                ██╔════╝██║    ██║██╔══██╗██╔════╝╚══██╔══╝██║██║ ██╔╝   ██║  ██║██╔═══██╗██╔════╝╚══██╔══╝██╔════╝██║     
                ███████╗██║ █╗ ██║███████║███████╗   ██║   ██║█████╔╝    ███████║██║   ██║███████╗   ██║   █████╗  ██║     
                ╚════██║██║███╗██║██╔══██║╚════██║   ██║   ██║██╔═██╗    ██╔══██║██║   ██║╚════██║   ██║   ██╔══╝  ██║     
                ███████║╚███╔███╔╝██║  ██║███████║   ██║   ██║██║  ██╗   ██║  ██║╚██████╔╝███████║   ██║   ███████╗███████╗
                ╚══════╝ ╚══╝╚══╝ ╚═╝  ╚═╝╚══════╝   ╚═╝   ╚═╝╚═╝  ╚═╝   ╚═╝  ╚═╝ ╚═════╝ ╚══════╝   ╚═╝   ╚══════╝╚══════╝

                                                        ╦ ╦╦═╗╔═╗╔╗╔╔═╗  ╦ ╔╗╔╔═╗╦ ╦╔╦╗
                                                        ║║║╠╦╝║ ║║║║║ ╦  ║ ║║║╠═╝║ ║ ║ 
                                                        ╚╩╝╩╚═╚═╝╝╚╝╚═╝  ╩ ╝╚╝╩  ╚═╝ ╩


                ''')
main()

array[0] = 1
array[1] = 5