def function2(dividend, divisor):
  try:
    if divisor==2:
      raise ValueError ("We don't like divisor 2")


    print(dividend/divisor)
    print("WELL DONE")
    return dividend/divisor
  except ZeroDivisionError as e:
    print(f"Exception: {type(e).__name__}.")
    print(f"Message: {str(e)}.")
  else:
    print("well done genius")
  finally:
    print("goodbye")

def function1(dividend, divisor):
  return function2(dividend, divisor)


def main(dividend, divisor):
  # try:
  #   return function1(dividend, divisor)
  # except ValueError as e:
  #   print(f"Exception: {type(e).__name__}.")
  #   print(f"Message: {str(e)}.")

  return function1(dividend, divisor)

main(10,2)